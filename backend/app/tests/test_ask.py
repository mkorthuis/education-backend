"""
Tests for Ask NH Education Facts, run against the local database with a fake Claude client:

    docker exec -w /app education-backend-backend-1 python -m unittest app.tests.test_ask -v
"""
import io
import json
from datetime import date, timedelta
import time
import unittest
from types import SimpleNamespace
from unittest import mock

from fastapi.testclient import TestClient
from sqlalchemy import delete, func, inspect, text
from sqlmodel import Session, select

from app.api.v1.routes import ask as ask_route
from app.core.config import settings
from app.core.db import engine
from app.main import app
from app.model.ask import AskQuestion
from app.service.internal import owner_notice
from app.service.internal.ask import ask_service, question_log, quick_check, strong_answer
from app.service.internal.ask.ask_service import AskFailed, AskLimitReached, AskUnavailable, DatasetRegistry, build_answer
from app.service.internal.ask.data_tools import DataToolError, get_data


def tool_use(block_id, name, tool_input):
    return SimpleNamespace(type="tool_use", id=block_id, name=name, input=tool_input)


def reply(stop_reason, *content):
    return SimpleNamespace(stop_reason=stop_reason, content=list(content), usage={})


def final(payload):
    return reply("end_turn", SimpleNamespace(type="text", text=json.dumps(payload)))


def plain(text):
    return final({"status": "answered", "answer": [text], "charts": [], "tables": [], "references": [], "follow_ups": []})


class FakeStream:
    """A streamed response: its text a few characters at a time, `pause` seconds apart, then the whole message."""

    def __init__(self, response, pause=0):
        self.response = response
        self.pause = pause

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def __iter__(self):
        for block in self.response.content:
            if block.type != "text":
                continue
            for start in range(0, len(block.text), 7):
                time.sleep(self.pause)
                yield SimpleNamespace(type="text", text=block.text[start:start + 7])

    def get_final_message(self):
        return self.response


class FakeClient:
    """Plays back Claude's responses in order, each after `delay` seconds (its text `pause` seconds a
    piece), and records each request. `created` are the replies to its calls that aren't streamed (the
    quick check, and gathering for the stronger model); without any left, the check finds nothing wrong."""

    def __init__(self, responses, delay=0, pause=0, created=()):
        self.responses = list(responses)
        self.created = list(created)
        self.create_requests = []
        self.delay = delay
        self.pause = pause
        self.requests = []
        self.messages = SimpleNamespace(stream=self._stream, create=self._create)

    def _create(self, **kwargs):
        self.create_requests.append(kwargs)
        return self.created.pop(0) if self.created else final({"fixes": []})

    def _stream(self, **kwargs):
        self.requests.append(kwargs)
        time.sleep(self.delay)
        return FakeStream(self.responses.pop(0), self.pause)


class AskTests(unittest.TestCase):
    def setUp(self):
        self.session = Session(engine)
        # No Redis: the daily count and answer cache stay in memory for the test
        self.patches = [
            mock.patch.object(ask_service, "_redis", return_value=None),
            mock.patch.object(ask_service.settings, "ANTHROPIC_API_KEY", "test-key"),
            mock.patch.object(ask_service.settings, "ASK_DAILY_LIMIT", 2),
            # Take More Time answers with the usual model unless a test says otherwise
            mock.patch.object(ask_service.settings, "ASK_STRONG_DAILY_LIMIT", 0),
        ]
        for patch in self.patches:
            patch.start()
        ask_service._memory_counts.clear()
        ask_service._memory_answers.clear()
        # Questions the tests log are removed afterwards
        self.last_logged = self.session.exec(select(func.max(AskQuestion.id))).one() or 0

    def tearDown(self):
        for patch in self.patches:
            patch.stop()
        self.session.exec(delete(AskQuestion).where(AskQuestion.id > self.last_logged))
        self.session.commit()
        self.session.close()

    def logged(self):
        """The questions logged during the test, oldest first"""
        with Session(engine) as session:
            return session.exec(select(AskQuestion).where(AskQuestion.id > self.last_logged).order_by(AskQuestion.id)).all()

    def answer(self, question, history=None, place=None):
        """As the route answers: a saved answer, or a new one within the daily limit."""
        earlier, saved = ask_service.prepare_question(question, history, place=place)
        return saved or ask_service.answer_afresh(self.session, question, earlier, place=place)

    def run_with(self, responses, question="How many students graduate in New Hampshire?"):
        client = FakeClient(responses)
        with mock.patch.object(ask_service, "_client", client):
            return self.answer(question), client

    def deep_answer(self, client, question, place=None):
        with mock.patch.object(ask_service, "_client", client):
            earlier, saved = ask_service.prepare_question(question, None, deep=True, place=place)
            self.assertIsNone(saved)
            written = []
            return ask_service.answer_afresh(self.session, question, earlier, deep=True, on_text=written.append, place=place), written

    def test_take_more_time_has_a_stronger_model_write_the_answer_and_its_own_saved_answers(self):
        question, concord = "How many students does Concord have?", {"kind": "district", "id": 111, "name": "Concord", "page": "/district/111"}
        ready = reply("tool_use", tool_use("g1", "ready_to_answer", {}))
        client = FakeClient([plain("Concord has 3,900 students.")], created=[ready])
        with mock.patch.object(ask_service.settings, "ASK_STRONG_DAILY_LIMIT", 5):
            answer, written = self.deep_answer(client, question, concord)
        self.assertEqual(answer["answer"], ["Concord has 3,900 students."])
        self.assertEqual(written[-1], ["Concord has 3,900 students."])
        # The usual model looks things up; the stronger one only writes, from what fits the question
        self.assertEqual(client.create_requests[0]["model"], ask_service.settings.ASK_MODEL)
        self.assertEqual(client.requests[0]["model"], ask_service.settings.ASK_STRONG_MODEL)
        self.assertEqual([tool["name"] for tool in client.requests[0]["tools"]], ["search_facts"])
        self.assertIn("<material>", client.requests[0]["messages"][0]["content"])
        # Saved for the next to ask it that way, not for the usual way
        self.assertTrue(ask_service.prepare_question(question, None, deep=True, place=concord)[1]["cached"])
        self.assertIsNone(ask_service.prepare_question(question, None, place=concord)[1])

    def test_take_more_time_stops_at_its_limit_and_the_owner_hears_once(self):
        api = TestClient(app)
        left = lambda: api.get(f"{settings.API_V1_STR}/ask/options").json()["more_time"]
        with mock.patch.object(ask_service.settings, "ASK_STRONG_DAILY_LIMIT", 2), mock.patch.object(ask_service.owner_notice, "send_soon") as notice:
            self.assertTrue(left())
            self.assertTrue(ask_service.take_strong_slot())
            self.assertTrue(left())
            notice.assert_not_called()
            # The last one is given, the switch goes and the owner hears
            self.assertTrue(ask_service.take_strong_slot())
            self.assertFalse(left())
            notice.assert_called_once()
            self.assertIn("today's limit of 2", notice.call_args.args[0])
            # One asked while the last one went gets the usual answer, saved as a usual one
            client = FakeClient([plain("Bedford has 4,000 students.")])
            answer, _ = self.deep_answer(client, "How many students does Bedford have?")
            self.assertEqual({request["model"] for request in client.requests}, {ask_service.settings.ASK_MODEL})
            self.assertNotIn("usual", answer)
            self.assertTrue(ask_service.prepare_question("How many students does Bedford have?", None)[1]["cached"])
            notice.assert_called_once()
        # Turned off altogether, or with no key, it's never offered
        self.assertFalse(left())
        with mock.patch.object(ask_service.settings, "ASK_STRONG_DAILY_LIMIT", 2), mock.patch.object(ask_service.settings, "ANTHROPIC_API_KEY", ""):
            self.assertFalse(ask_service.more_time_left())

    def test_the_usual_model_answers_when_the_stronger_one_cant(self):
        ready = reply("tool_use", tool_use("g1", "ready_to_answer", {}))
        client = FakeClient([reply("max_tokens"), plain("87.5% graduated.")], created=[ready])
        with mock.patch.object(ask_service.settings, "ASK_STRONG_DAILY_LIMIT", 5):
            answer, _ = self.deep_answer(client, "How many students graduate?")
        self.assertEqual(answer["answer"], ["87.5% graduated."])

    def test_the_stronger_model_is_never_used_when_it_cant_be_counted(self):
        broken = SimpleNamespace(incr=mock.Mock(side_effect=RuntimeError("Redis is down")), get=mock.Mock(side_effect=RuntimeError("Redis is down")))
        with mock.patch.object(ask_service, "_redis", return_value=broken), mock.patch.object(ask_service.settings, "ASK_STRONG_DAILY_LIMIT", 25):
            self.assertFalse(ask_service.take_strong_slot())
            self.assertFalse(ask_service.more_time_left())
            # The usual answers go on
            ask_service.take_daily_slot()

    def test_the_owners_notice_is_emailed_or_else_logged(self):
        mail = {"NOTICE_SMTP_HOST": "smtp.example.com", "NOTICE_SMTP_USER": "site@example.com", "NOTICE_SMTP_PASSWORD": "test", "NOTICE_TO": "owner@example.com"}
        with mock.patch.multiple(owner_notice.settings, **mail), mock.patch.object(owner_notice.smtplib, "SMTP") as smtp, self.assertLogs(owner_notice.logger):
            self.assertTrue(owner_notice.send("The limit", "All used."))
            server = smtp.return_value.__enter__.return_value
            # Never signs in before the connection is encrypted
            self.assertEqual([call[0] for call in server.method_calls], ["starttls", "login", "send_message"])
            message = server.send_message.call_args.args[0]
            self.assertEqual((message["To"], message["Subject"]), ("owner@example.com", "NH Education Facts: The limit"))
            smtp.side_effect = OSError("no route")
            self.assertFalse(owner_notice.send("The limit", "All used."))
        with mock.patch.multiple(owner_notice.settings, **{**mail, "NOTICE_SMTP_PASSWORD": ""}), mock.patch.object(owner_notice.smtplib, "SMTP") as smtp, \
                self.assertLogs(owner_notice.logger, "WARNING") as log:
            self.assertFalse(owner_notice.send("The limit", "All used."))
            smtp.assert_not_called()
            self.assertIn("The limit", log.output[0])

    def test_a_long_datasets_material_keeps_the_top_of_a_ranking_and_the_latest_years(self):
        ranking = {"id": "d1", "columns": ["District", "Cost"], "rows": [[f"Town {n}", 900 - n] for n in range(170)]}
        years = {"id": "d2", "columns": ["Year", "Students"], "rows": [[f"{y}-{(y + 1) % 100:02}", y] for y in range(1980, 2026)]}
        lines = [json.loads(line) for line in strong_answer.material("Which spends the most?", [json.dumps({"datasets": [ranking, years]})]).split("\n")]
        self.assertEqual(lines[0]["rows"][0][0], "Town 0")
        self.assertEqual(lines[1]["rows"][-1][0], "2025-26")
        self.assertEqual({len(line["rows"]) for line in lines}, {strong_answer.MAX_ROWS})

    def test_a_ranking_covers_the_state_unless_it_asks_about_the_pages_district(self):
        hudson, asked = {"kind": "district", "id": 267, "name": "Hudson"}, {"measure": "graduation_rate", "district_id": 267}
        given = lambda question: strong_answer._ranking_input("rank_schools", asked, question, hudson)["district_id"]
        self.assertIsNone(given("Which high schools have the highest graduation rates?"))
        self.assertEqual(given("Which of our schools has the best reading scores?"), 267)
        self.assertEqual(given("Which Hudson school has the best reading scores?"), 267)

    def test_the_writers_instructions_leave_out_only_what_it_cant_use(self):
        # Each rule left out is one line of the instructions, so rewording one doesn't quietly bring it back
        rules = ask_service.FULL_PROMPT.split("\n")
        for start in [*strong_answer.TOOL_RULES, *strong_answer.TOPIC_RULES]:
            self.assertEqual(sum(rule.startswith(start) for rule in rules), 1, start)
        self.assertIn(strong_answer.LOOKUP_RULE, ask_service.FULL_PROMPT)
        self.assertNotIn("- Property tax:", strong_answer.writer_prompt("How many students are there?"))
        self.assertIn("- Property tax:", strong_answer.writer_prompt("What is the school tax rate?"))
        self.assertIn(ask_service.FULL_LENGTH, ask_service.FULL_PROMPT)

    def test_a_quick_check_corrects_the_draft_and_never_loses_it(self):
        concord = {"kind": "district", "id": 111, "name": "Concord", "page": "/district/111"}
        fix = final({"fixes": [{"find": "It fell to 4,100.", "replace": "It rose to 4,100."}, {"find": "Not in the draft.", "replace": "New."}]})
        client = FakeClient([plain("Concord had 3,900 students. It fell to 4,100.")], created=[fix])
        with mock.patch.object(ask_service, "_client", client):
            answer = self.answer("How many students does Concord have?", place=concord)
        self.assertEqual(answer["answer"], ["Concord had 3,900 students. It rose to 4,100."])
        self.assertIn("It fell to 4,100.", client.create_requests[0]["messages"][0]["content"])
        # One that fails leaves the draft as it was
        client = FakeClient([plain("Concord spends $24,351.")], created=[reply("end_turn")])
        with mock.patch.object(ask_service, "_client", client), self.assertLogs(quick_check.logger, "WARNING"):
            self.assertEqual(self.answer("What does Concord spend?", place=concord)["answer"], ["Concord spends $24,351."])
        # Nor can fixes empty an answer, or put a link in it
        self.assertEqual(quick_check.corrected(["One."], [{"find": "One.", "replace": ""}]), ["One."])
        self.assertEqual(quick_check.corrected(["One."], [{"find": "One.", "replace": "See https://example.com"}]), ["One."])

    def test_a_pages_question_comes_with_the_facts_that_match_it_from_every_topic(self):
        # Mascenic's 2026 enrollment study is filed under closing schools, not enrollment or buildings
        mascenic = {"kind": "district", "id": 342, "name": "Mascenic Regional", "page": "/district/342"}
        client = FakeClient([plain("It projects slow growth.")])
        with mock.patch.object(ask_service, "_client", client):
            self.answer("What did the 2026 enrollment study project for the next ten years?", place=mascenic)
        message = client.requests[0]["messages"][0]["content"]
        self.assertIn("Barker", message)
        self.assertIn(f"<today>{ask_service.datetime.now(ask_service.NH_TIME):%B %-d, %Y}</today>", message)
        # Its enrollment comes too, and the research's own marks and links don't
        self.assertIn('"page": "/district/342/enrollment"', message)
        self.assertNotIn("(derived)", message)
        self.assertNotIn("_source", message)

    def test_lists_and_long_answers_are_kept_whole(self):
        registry = DatasetRegistry()
        paragraphs = ["The study has four options:\n- Keep both schools\n- Add town uses", "3. Combine them in one", "4. Build new", "It is due in January.", "The board votes in March."]
        built = build_answer({"status": "answered", "answer": paragraphs}, registry)["answer"]
        self.assertEqual(built[:3], ["The study has four options:", "Keep both schools", "Add town uses"])
        self.assertEqual(built[-1], "The board votes in March.")

    def test_only_the_main_tools_are_strict(self):
        # The API compiles strict tools into one grammar and refuses it past a size limit, which no test
        # here can reach: a new strict tool needs a real question asked first
        strict = {tool["name"] for tool in ask_service.all_tools() if tool.get("strict")}
        self.assertEqual(strict, {"find_places", "get_data", "list_schools", "compare_places"})

    def test_charts_are_asked_for_whenever_an_answer_gives_figures(self):
        self.assertIn("show them in at least one chart or table", ask_service.SYSTEM_PROMPT)

    def test_charts_use_the_database_and_links_must_be_real_pages(self):
        graduation = get_data(self.session, "graduation", "state")["datasets"][0]
        answer, client = self.run_with([
            reply("tool_use", tool_use("t1", "get_data", {"topic": "graduation", "level": "state", "id": None})),
            final({
                "status": "answered",
                "answer": ["87.5% of the class of 2025 graduated in four years."],
                "charts": [{"dataset": "d1", "kind": "line", "title": "Graduation rate", "series": ["Graduated", "Not a column"]}],
                "tables": [{"dataset": "d1", "title": "By class", "columns": ["Graduated"]}],
                "references": [
                    {"label": "Graduation", "path": "https://www.nhfacts.com/state/outcomes"},
                    {"label": "Made up", "path": "/district/999999/outcomes"},
                ],
                "follow_ups": ["How does Concord compare?"],
            }),
        ])
        # The tool result went back to Claude as one message, with dataset ids
        tool_results = client.requests[1]["messages"][-1]["content"]
        self.assertEqual(json.loads(tool_results[0]["content"])["datasets"][0]["id"], "d1")
        chart = answer["charts"][0]
        self.assertEqual(chart["series"], ["Graduated"])
        self.assertEqual([p["label"] for p in chart["points"]], [row[0] for row in graduation["rows"]])
        self.assertEqual([p["values"][0] for p in chart["points"]], [row[1] for row in graduation["rows"]])
        # The table always keeps its label column
        self.assertEqual(answer["tables"][0]["columns"], ["Class", "Graduated"])
        self.assertEqual(answer["references"], [{"label": "Graduation", "path": "/state/outcomes"}])
        self.assertFalse(answer["cached"])

    def test_tool_errors_go_back_to_claude(self):
        answer, client = self.run_with([
            reply("tool_use", tool_use("t1", "get_data", {"topic": "spending", "level": "district", "id": 999999})),
            final({"status": "no_data", "answer": ["The site has no data for that district."], "charts": [], "tables": [], "references": [], "follow_ups": []}),
        ])
        result = client.requests[1]["messages"][-1]["content"][0]
        self.assertTrue(result["is_error"])
        self.assertIn("No public school district has id 999999", result["content"])
        self.assertEqual(answer["status"], "no_data")

    def test_repeat_questions_come_from_the_cache_and_the_daily_limit_holds(self):
        response = lambda: final({"status": "answered", "answer": ["Yes."], "charts": [], "tables": [], "references": [], "follow_ups": []})
        first, _ = self.run_with([response()], "Question one?")
        again, client = self.run_with([], "question ONE")
        self.assertTrue(again["cached"])
        self.assertEqual(client.requests, [])
        self.run_with([response()], "Question two?")
        with self.assertRaises(AskLimitReached):
            self.run_with([response()], "Question three?")

    def test_without_a_daily_limit_questions_are_counted_but_never_refused(self):
        response = lambda: final({"status": "answered", "answer": ["Yes."], "charts": [], "tables": [], "references": [], "follow_ups": []})
        with mock.patch.object(ask_service.settings, "ASK_DAILY_LIMIT", None):
            for n in range(3):
                self.run_with([response()], f"Question {n}?")
            self.assertEqual(list(ask_service._memory_counts.values()), [3])
        with mock.patch.object(ask_service.settings, "ASK_DAILY_LIMIT", 0):
            with self.assertRaises(AskUnavailable):
                self.run_with([response()], "Question four?")

    def test_follow_ups_bring_the_last_ten_earlier_questions_and_are_cached_with_them(self):
        response = lambda: final({"status": "answered", "answer": ["Science was 38%."], "charts": [], "tables": [], "references": [], "follow_ups": []})
        history = [{"question": f"Old question {n}?", "answer": ["An answer."]} for n in range(12)]
        history.append({"question": "How did Concord do in math?", "answer": ["Concord was 40% in math.", "x" * 5000]})
        client = FakeClient([response()])
        with mock.patch.object(ask_service, "_client", client):
            self.answer("What about science?", history)
        message = client.requests[0]["messages"][0]["content"]
        # The last ten, oldest first, each answer trimmed, then the new question
        self.assertNotIn("Old question 2?", message)
        self.assertLess(message.index("Old question 3?"), message.index("How did Concord do in math?"))
        self.assertIn("<answer_start>Concord was 40% in math.", message)
        self.assertLess(len(message), 4000)
        self.assertTrue(message.endswith("<new_question>What about science?</new_question>"))
        # Saved with its context: the same words after another question are asked afresh
        self.assertTrue(self.answer("what about science", history)["cached"])
        other = [{"question": "How did Bedford do in math?", "answer": ["Bedford was 75%."]}]
        client = FakeClient([response()])
        with mock.patch.object(ask_service, "_client", client):
            self.assertFalse(self.answer("What about science?", other)["cached"])
        self.assertIn("Bedford", client.requests[0]["messages"][0]["content"])

    def test_a_question_stops_at_the_time_limit(self):
        slow_lookup = reply("tool_use", tool_use("t1", "get_data", {"topic": "graduation", "level": "state", "id": None}))
        client = FakeClient([slow_lookup, plain("Too late.")], delay=0.06)
        with mock.patch.object(ask_service, "_client", client), mock.patch.object(ask_service, "TIME_LIMIT", 0.05):
            with self.assertRaises(AskFailed):
                self.answer("How many students graduate?")
        # Each request may take only what's left of the limit, and none starts after it
        self.assertEqual(len(client.requests), 1)
        self.assertLessEqual(client.requests[0]["timeout"], 0.05)

    def test_new_answers_stream_while_they_are_written(self):
        api = TestClient(app)
        url = f"{settings.API_V1_STR}/ask"
        with mock.patch.object(ask_route, "KEEP_ALIVE_SECONDS", 0.01), mock.patch.object(ask_route, "TEXT_SECONDS", 0.01):
            client = FakeClient([plain("Yes.")], delay=0.1)
            with mock.patch.object(ask_service, "_client", client):
                response = api.post(url, json={"question": "Is this streamed?"})
            # Spaces while Claude works, then the answer, which still reads as JSON
            self.assertEqual(response.status_code, 200)
            self.assertTrue(response.text.startswith("  "))
            self.assertEqual(response.json()["answer"], ["Yes."])
            self.assertFalse(response.json()["cached"])
            # Asked again: the saved answer, at once
            self.assertTrue(api.post(url, json={"question": "is this streamed"}).json()["cached"])
            # A failure once streaming has started is a message with no answer
            client = FakeClient([reply("max_tokens")], delay=0.05)
            with mock.patch.object(ask_service, "_client", client):
                response = api.post(url, json={"question": "Will this fail?"})
            self.assertEqual(response.status_code, 200)
            self.assertEqual(set(response.json()), {"detail"})

    def test_every_question_is_logged_with_its_outcome_and_never_who_asked(self):
        api = TestClient(app)
        url = f"{settings.API_V1_STR}/ask"
        history = [{"question": "How did Concord do in math?", "answer": ["Concord was 40% in math."]}]
        response = lambda: final({"status": "answered", "answer": ["Science was 38%."], "charts": [], "tables": [], "references": [], "follow_ups": []})
        concord = {"kind": "district", "id": 111}
        with mock.patch.object(ask_service, "_client", FakeClient([response()])):
            api.post(url, json={"question": "What about science?", "history": history, "deep": True, "place": concord})
        api.post(url, json={"question": "what about SCIENCE", "history": history, "deep": True, "place": concord})
        with mock.patch.object(ask_service, "_client", FakeClient([reply("max_tokens")])):
            api.post(url, json={"question": "Will this fail?"})
        # The limit is two new answers a day here
        api.post(url, json={"question": "Is the limit reached?"})
        with mock.patch.object(ask_service.settings, "ASK_DAILY_LIMIT", 0):
            api.post(url, json={"question": "Is asking off?"})
        rows = self.logged()
        self.assertEqual([(row.question, row.earlier_questions, row.deep, row.status, row.cached, row.place_kind, row.place_id) for row in rows], [
            ("What about science?", ["How did Concord do in math?"], True, "answered", False, "district", 111),
            ("what about SCIENCE", ["How did Concord do in math?"], True, "answered", True, "district", 111),
            ("Will this fail?", [], False, "failed", False, None, None),
            ("Is the limit reached?", [], False, "limit", False, None, None),
            ("Is asking off?", [], False, "unavailable", False, None, None),
        ])
        self.assertIsNotNone(rows[0].seconds)
        self.assertIsNone(rows[1].seconds)
        # Nothing about who asked
        columns = {column["name"] for column in inspect(engine).get_columns("ask_question")}
        self.assertEqual(columns, {"id", "question", "earlier_questions", "deep", "cached", "status", "seconds", "place_kind", "place_id",
                                   "date_created", "date_updated"})
        # Exported newest first
        out = io.StringIO()
        self.assertGreaterEqual(question_log.export_csv(1, out), 5)
        lines = out.getvalue().splitlines()
        self.assertEqual(lines[0], "asked_at_utc,question,earlier_questions,status,cached,more_time,seconds,place_kind,place_id")
        self.assertIn(",Is asking off?,,unavailable,False,False,", lines[1])
        self.assertEqual(sum(line.endswith(",district,111") for line in lines[1:6]), 2)

    def test_questions_are_kept_for_a_year(self):
        old = AskQuestion(question="Asked over a year ago?", deep=False, date_created=question_log._utc_now() - timedelta(days=366))
        recent = AskQuestion(question="Asked this year?", deep=False, date_created=question_log._utc_now() - timedelta(days=364))
        self.session.add_all([old, recent])
        self.session.commit()
        question_log.record_question("Asked today?", [], False)
        self.assertEqual([row.question for row in self.logged()], ["Asked this year?", "Asked today?"])

    def test_a_question_is_answered_when_it_cant_be_logged(self):
        with mock.patch.object(question_log, "Session", side_effect=RuntimeError("database down")):
            self.assertIsNone(question_log.record_question("Is the log down?", [], False))
            question_log.record_outcome(5, "answered")
            with mock.patch.object(ask_service, "_client", FakeClient([plain("Yes.")])):
                response = TestClient(app).post(f"{settings.API_V1_STR}/ask", json={"question": "Is the log down?"})
        self.assertEqual(response.json()["answer"], ["Yes."])
        self.assertEqual(self.logged(), [])

    def test_answers_can_be_shown_as_they_re_written(self):
        api = TestClient(app)
        url = f"{settings.API_V1_STR}/ask"
        paragraphs = ["Concord spent $24,351 per student in 2024, more than the state's $21,000.", "That's up 4% from 2023."]
        with mock.patch.object(ask_route, "TEXT_SECONDS", 0.01):
            client = FakeClient([final({"status": "answered", "answer": paragraphs})], pause=0.02)
            with mock.patch.object(ask_service, "_client", client):
                response = api.post(url, json={"question": "How much does Concord spend?", "stream": True})
        lines = [json.loads(line) for line in response.text.splitlines() if line.strip()]
        partials = [line["partial"] for line in lines[:-1]]
        # The paragraphs grow, each update starting where the one before left off, then the answer
        self.assertGreater(len(partials), 3)
        for before, after in zip(partials, partials[1:]):
            self.assertTrue(len(after) >= len(before) and after[len(before) - 1].startswith(before[-1]))
        for partial in partials:
            self.assertTrue(all(paragraph in paragraphs or any(full.startswith(paragraph) for full in paragraphs) for paragraph in partial))
        self.assertEqual(lines[-1]["answer"], paragraphs)

    def test_the_answer_written_so_far_reads_from_unfinished_json(self):
        partial = ask_service.partial_answer
        self.assertEqual(partial('{"status": "answered", "ans'), [])
        self.assertEqual(partial('{"status": "answered", "answer": ['), [])
        self.assertEqual(partial('{"status": "answered", "answer": ["Concord sp'), ["Concord sp"])
        self.assertEqual(partial('{"status": "answered", "answer": ["One.", "Two'), ["One.", "Two"])
        self.assertEqual(partial('{"status": "answered", "answer": ["One.", "Two."], "charts": [{"title": "x'), ["One.", "Two."])
        # An escape cut off partway waits for the rest of it
        self.assertEqual(partial('{"answer": ["The \\"best'), ['The "best'])
        self.assertEqual(partial('{"answer": ["The \\'), ["The "])
        self.assertEqual(partial('{"answer": ["Caf\\u00'), ["Caf"])
        self.assertEqual(partial('{"answer": ["Caf\\u00e9'), ["Café"])
        self.assertEqual(partial('{"answer": ["C:\\\\'), ["C:\\"])
        self.assertEqual(partial('{"answer": ["Hi \\ud83d'), ["Hi "])
        # A declined question shows nothing until its message
        self.assertEqual(partial('{"status": "declined", "answer": ["This site can'), [])

    def test_the_route_refuses_questions_it_cant_take(self):
        api = TestClient(app)
        url = f"{settings.API_V1_STR}/ask"
        self.assertEqual(api.post(url, json={"question": "x" * 501}).status_code, 400)
        self.assertEqual(api.post(url, json={"question": "Hi?", "history": [{"question": "Q?", "answer": ["A."]}] * 21}).status_code, 422)
        # A page the site has: not a private school's, or a town's
        self.assertEqual(api.post(url, json={"question": "Hi?", "place": {"kind": "school", "id": 20290}}).status_code, 400)
        self.assertEqual(api.post(url, json={"question": "Hi?", "place": {"kind": "town", "id": 111}}).status_code, 422)
        with mock.patch.object(ask_service.settings, "ANTHROPIC_API_KEY", ""):
            self.assertEqual(api.post(url, json={"question": "Any key?"}).status_code, 503)
        with mock.patch.object(ask_service, "_client", FakeClient([plain("One."), plain("Two.")])):
            api.post(url, json={"question": "First?"})
            api.post(url, json={"question": "Second?"})
            self.assertEqual(api.post(url, json={"question": "Third?"}).status_code, 429)

    def test_declined_answers_have_no_fallback_links_and_aren_t_cached(self):
        answer, _ = self.run_with([reply("refusal")], "Tell me about my neighbor's kid")
        self.assertEqual(answer["status"], "declined")
        self.assertEqual(answer["references"], [])
        self.assertIsNone(ask_service.cached_answer("Tell me about my neighbor's kid"))

    def test_answers_without_links_point_to_the_data_used(self):
        registry = DatasetRegistry()
        registry.add(get_data(self.session, "spending", "district", 111))
        answer = build_answer({"status": "answered", "answer": ["Concord spent $24,351 per student."], "references": []}, registry)
        self.assertEqual(answer["references"][0]["path"], "/district/111/financials")

    def test_a_chart_keeps_one_unit_and_tables_give_each_column_s(self):
        registry = DatasetRegistry()
        registry.add(get_data(self.session, "graduation", "state"))
        answer = build_answer({
            "status": "answered", "answer": ["..."],
            "charts": [{"dataset": "d1", "kind": "line", "title": "Classes", "series": ["Graduated", "Students in class"]}],
            "tables": [{"dataset": "d1", "title": "Classes", "columns": ["Graduated", "Students in class"]}],
        }, registry)
        self.assertEqual(answer["charts"][0]["series"], ["Graduated"])
        self.assertEqual(answer["charts"][0]["unit"], "percent")
        self.assertEqual(answer["tables"][0]["units"], [None, "percent", "count"])

    def test_rankings_sort_every_district_and_charts_can_show_the_top(self):
        answer, client = self.run_with([
            reply("tool_use", tool_use("t1", "rank_districts", {"measure": "cost_per_student", "order": "highest"})),
            final({
                "status": "answered", "answer": ["..."],
                "charts": [{"dataset": "d1", "kind": "bar", "title": "Top 5", "series": ["Cost per student"], "first_rows": 5}],
                "tables": [], "follow_ups": [],
                "references": [],
            }),
        ], "Which districts spend the most per student?")
        sent = json.loads(client.requests[1]["messages"][-1]["content"][0]["content"])
        ranking = sent["datasets"][0]
        values = [row[1] for row in ranking["rows"]]
        self.assertEqual(values, sorted(values, reverse=True))
        self.assertGreater(len(values), 100)
        points = answer["charts"][0]["points"]
        self.assertEqual([p["values"][0] for p in points], values[:5])
        # Every district in the ranking can be linked to
        registry = DatasetRegistry()
        registry.add_ranking({"datasets": [], "districts": [{"name": "Concord", "page": "/district/111/financials"}]})
        self.assertIn("/district/111/financials", registry.pages)

    def test_general_answers_keep_only_the_links_claude_chose(self):
        registry = DatasetRegistry()
        registry.add(get_data(self.session, "efa", "state"))
        answer = build_answer({"status": "general", "answer": ["An IEP is a written plan for a student with a disability."], "references": []}, registry)
        self.assertEqual(answer["status"], "general")
        self.assertEqual(answer["references"], [])
        answer = build_answer({"status": "general", "answer": ["..."], "references": [{"label": "EFAs", "path": "/state/efa"}]}, registry)
        self.assertEqual(answer["references"], [{"label": "EFAs", "path": "/state/efa"}])

    def test_only_charts_of_the_state_test_by_year_are_marked_as_its_results(self):
        from app.service.internal.ask.data_tools import compare_places
        from app.service.internal.ask.national_tools import naep_results
        scores = get_data(self.session, "test_scores", "district", 111)["datasets"]
        # Its results by year, by grade over the years among them, but not one year's by group or grade
        self.assertEqual([data["title"] for data in scores if data.get("state_test")],
                         [data["title"] for data in scores if data["columns"][0] == "School year"])
        self.assertTrue(any("by grade and year" in data["title"] for data in scores if data.get("state_test")))
        self.assertTrue(any(not data.get("state_test") for data in scores))
        # Places side by side: each subject by year, but not the latest year's table
        compared = compare_places(self.session, "test_scores", [{"level": "district", "id": 111}, {"level": "state", "id": None}])["datasets"]
        self.assertEqual([bool(data.get("state_test")) for data in compared], [True, True, True, False])
        # Other data, and NAEP, a different test, aren't
        others = [*get_data(self.session, "enrollment", "district", 111)["datasets"],
                  *compare_places(self.session, "graduation", [{"level": "district", "id": 111}, {"level": "state", "id": None}])["datasets"],
                  *naep_results(self.session, "math", 8, "at_or_above_proficient", ["NH", "US"], "All students")["datasets"]]
        self.assertFalse(any(data.get("state_test") for data in others))

        # The chart drawn from them says so
        registry = DatasetRegistry()
        registry.add({"datasets": [scores[0], others[0]]})
        answer = build_answer({
            "status": "answered", "answer": ["..."], "tables": [],
            "charts": [{"dataset": "d1", "kind": "line", "title": "Proficiency", "series": ["Math"]},
                       {"dataset": "d2", "kind": "line", "title": "Students", "series": [others[0]["columns"][1]]}],
        }, registry)
        self.assertEqual([chart["state_test"] for chart in answer["charts"]], [True, False])

    def test_compare_places_lines_places_up_by_year(self):
        from app.service.internal.ask.data_tools import compare_places
        result = compare_places(self.session, "spending", [{"level": "district", "id": 111}, {"level": "state", "id": None}])
        trend = result["datasets"][0]
        self.assertEqual(trend["columns"], ["School year", "Concord", "New Hampshire"])
        concord = {row[0]: row[1] for row in get_data(self.session, "spending", "district", 111)["datasets"][0]["rows"]}
        self.assertEqual({row[0]: row[1] for row in trend["rows"] if row[1] is not None}, {k: v for k, v in concord.items() if v is not None})
        latest = result["datasets"][-1]
        self.assertEqual([row[0] for row in latest["rows"]], ["Concord", "New Hampshire"])
        with self.assertRaises(DataToolError):
            compare_places(self.session, "spending", [{"level": "district", "id": 111}])

    def test_a_question_from_a_district_or_school_page_is_about_that_place(self):
        from app.service.internal.ask.data_tools import find_places, page_place
        concord = page_place(self.session, "district", 111)
        self.assertEqual({key: concord[key] for key in ("kind", "id", "name", "page")},
                         {"kind": "district", "id": 111, "name": "Concord", "page": "/district/111"})
        # As find_places gives it, with the districts whose students it takes
        self.assertEqual(concord, next(place for place in find_places(self.session, "Concord") if place.get("id") == 111))
        self.assertIn("Deerfield", [item["name"] for item in concord["takes_students_from"]])
        # A school as find_places gives it, with its district's name; a charter school has none
        high = page_place(self.session, "school", 20285)
        found = next(place for place in find_places(self.session, "Concord High") if place["id"] == 20285)
        self.assertEqual(high, {**found, "district": "Concord"})
        charter = page_place(self.session, "school", 28605)
        self.assertNotIn("district", charter)
        self.assertTrue(charter["type"].startswith("public charter school"))
        # Only the places find_places finds: not a private school, a former school or a charter's board
        for kind, ident in [("school", 20290), ("school", 20145), ("district", 727), ("district", 999999)]:
            with self.assertRaises(DataToolError, msg=(kind, ident)):
                page_place(self.session, kind, ident)

        # Claude gets the place first, and can link its pages and its district's without looking them up
        links = [{"label": "Concord High School", "path": "/school/20285"}, {"label": "Concord School District", "path": "/district/111"}]
        client = FakeClient([final({"status": "answered", "answer": ["Concord High graduated 90%."], "references": links})])
        with mock.patch.object(ask_service, "_client", client):
            answer = self.answer("What's the graduation rate?", place=high)
        message = client.requests[0]["messages"][0]["content"]
        today = f"<today>{ask_service.datetime.now(ask_service.NH_TIME):%B %-d, %Y}</today>\n"
        self.assertTrue(message.startswith(today + f"<asked_from_page>{json.dumps(high)}</asked_from_page>\n<question>What's the graduation rate?</question>"), message[:900])
        self.assertEqual(answer["references"], links)
        # Saved for that page: the same words on another page, or on none, are asked afresh
        self.assertTrue(self.answer("what's the graduation rate", place=high)["cached"])
        with mock.patch.object(ask_service.settings, "ASK_DAILY_LIMIT", None):
            for other in (concord, None):
                client = FakeClient([plain("Another place's answer.")])
                with mock.patch.object(ask_service, "_client", client):
                    self.assertFalse(self.answer("What's the graduation rate?", place=other)["cached"])
            # A follow-up has the page, then the earlier questions
            client = FakeClient([plain("Science was 38%.")])
            with mock.patch.object(ask_service, "_client", client):
                self.answer("What about science?", [{"question": "How did students do in math?", "answer": ["40%."]}], concord)
        message = client.requests[0]["messages"][0]["content"]
        shown = DatasetRegistry().add_places([concord])[0]
        self.assertTrue(message.startswith(f"{today}<asked_from_page>{json.dumps(shown)}</asked_from_page>\n<earlier_questions>"), message[:900])
        # What was found for it comes last
        self.assertIn("<new_question>What about science?</new_question>\n<found>\n", message)
        # The arrangements' links stay with the server
        self.assertNotIn("_source", message)
        self.assertIn("_source", concord["takes_students_from"][0])

    def test_find_places_says_where_a_district_s_students_go(self):
        from app.model.reference import DistrictService
        from app.service.internal.ask.data_tools import find_places
        jackson = next(place for place in find_places(self.session, "Jackson") if place.get("id") == 271)
        attend = [(item["name"], item["grades"], item["arrangement"], item.get("first_year"), item.get("last_year"), item.get("upcoming", False))
                  for item in jackson["students_attend"]]
        # Lowest grades first; the current Conway contract before the next, which hasn't started
        self.assertEqual(attend, [
            ("Bartlett", "grades 7 to 8", "tuition contract", "2026-27", "2028-29", False),
            ("Conway", "grades 9 to 12", "tuition contract", "2006-07", "2026-27", False),
            ("Conway", "grades 9 to 12", "tuition contract", "2027-28", "2031-32", True),
            ("Fryeburg Academy", "grades 9 to 12", "tuition contract", "2027-28", "2036-37", True),
        ])
        conway = jackson["students_attend"][1]
        self.assertEqual((conway["district_id"], conway["page"]), (113, "/district/113"))
        self.assertEqual(jackson["students_attend"][3]["type"], "private academy in ME")
        # Read both ways: Conway takes Jackson's and Bartlett's students, and a cooperative its members'
        conway = next(place for place in find_places(self.session, "Conway") if place.get("id") == 113)
        self.assertTrue({"Bartlett", "Jackson"} <= {item["name"] for item in conway["takes_students_from"]})
        coop = next(place for place in find_places(self.session, "Hollis Brookline") if place["kind"] == "district")
        self.assertEqual([(item["name"], item["grades"], item["arrangement"]) for item in coop["takes_students_from"]],
                         [("Brookline", "grades 7 to 12", "cooperative district"), ("Hollis", "grades 7 to 12", "cooperative district")])

        # An arrangement that has ended is left out
        ended = DistrictService(district_id_fk=271, receiving_district_id_fk=113, grade_low=5, grade_high=6, arrangement="tuition_contract",
                                ends=date.today() - timedelta(days=1), source_url="https://example.org/ended")
        self.session.add(ended)
        self.session.commit()
        try:
            with Session(engine) as session:
                found = next(place for place in find_places(session, "Jackson") if place.get("id") == 271)
            self.assertNotIn(f"a{ended.id}", [item["id"] for item in found["students_attend"]])
        finally:
            self.session.delete(ended)
            self.session.commit()

        # Claude reads them without their links, and an answer citing one links its source
        fryeburg = jackson["students_attend"][3]
        lookup = reply("tool_use", tool_use("t1", "find_places", {"query": "Jackson"}))
        cited = final({"status": "answered", "answer": ["From 2027-28, Jackson families can choose Fryeburg Academy."],
                       "sources": [{"id": fryeburg["id"], "reason": "Jackson's agreement with Fryeburg Academy"}]})
        answer, client = self.run_with([lookup, cited], "Can Jackson students go to Fryeburg Academy?")
        given = client.requests[1]["messages"][-1]["content"][0]["content"]
        self.assertIn(fryeburg["id"], given)
        self.assertNotIn(fryeburg["_source"]["url"], given)
        self.assertEqual(answer["sources"], [{"label": "Jackson students attending Fryeburg Academy", "url": fryeburg["_source"]["url"],
                                              "site": "drive.google.com", "as_of": None, "reasons": ["Jackson's agreement with Fryeburg Academy"]}])

    def test_schools_are_found_by_town_and_listed_by_district(self):
        from app.service.internal.ask.data_tools import find_places, list_schools
        found = [place["name"] for place in find_places(self.session, "Hampton") if place["kind"] == "school"]
        self.assertTrue(any("Marston" in name for name in found), found)
        schools = list_schools(self.session, 111)
        self.assertTrue(any(school["name"] == "Concord High School" for school in schools))
        self.assertTrue(all(school["page"].startswith("/school/") for school in schools))

    def test_find_places_gives_the_districts_whose_research_names_a_school_it_doesn_t_have(self):
        from app.service.internal.ask.data_tools import find_places
        # A regional career center isn't a school in the site's data, but Exeter's and Hampton's research name it
        found = find_places(self.session, "Seacoast School of Technology")
        named = found[0]
        self.assertEqual((named["kind"], named["name"]), ("named_in_research", "Seacoast School of Technology"))
        # Exeter Region Cooperative (SST's own district) leads with the sending districts, such as Winnacunnet
        # Cooperative and Raymond; their order follows how many facts each town's research has
        ids = [district["id"] for district in named["districts"]]
        self.assertIn(172, ids[:2])
        self.assertTrue({581, 453} <= set(ids), ids)
        self.assertTrue(all(district["page"] == f"/district/{district['id']}" and district["facts"] > 0 for district in named["districts"]))
        # A program known only by its name in the research
        self.assertEqual(find_places(self.session, "Project DRIVE")[0]["districts"][0]["id"], 357)  # Milford
        # Not for a place the site has, or a name no fact gives
        self.assertNotIn("named_in_research", [place["kind"] for place in find_places(self.session, "Exeter")])
        self.assertNotIn("named_in_research", [place["kind"] for place in find_places(self.session, "Hampton schools")])
        self.assertNotIn("named_in_research", [place["kind"] for place in find_places(self.session, "Zxqv Academy")])

    def test_find_places_gives_private_schools_and_charter_boards_the_research_has_facts_about(self):
        from app.service.internal.ask.data_tools import find_places
        from app.service.internal.ask.reference_tools import look_up_reference
        # A private school's facts are under its own district row, which isn't a public district
        woods = next(place for place in find_places(self.session, "Windham Woods School") if place["kind"] == "reference_place")
        self.assertEqual((woods["id"], woods["name"]), (1138, "Windham Woods School"))
        self.assertNotIn("page", woods)
        self.assertTrue(woods["type"].startswith("a private school"))
        # With the topics that hold its facts, so Claude knows where to look
        self.assertIn("town-school-options-nearby", woods["topics"])
        topics = look_up_reference(self.session, ["town-school-options-nearby"], woods["id"])["topics"]
        self.assertTrue(any("54,500" in fact["statement"] for fact in topics[0]["facts"]), topics[0]["facts"])
        # A charter school comes as a school, for its figures, and its board as a reference place, for its facts
        found = find_places(self.session, "Academy for Science and Design")
        self.assertIn("school", [place["kind"] for place in found])
        board = next(place for place in found if place["kind"] == "reference_place")
        self.assertEqual(board["id"], 725)
        self.assertTrue(board["type"].startswith("the board of a public charter school"))
        topics = look_up_reference(self.session, ["district-school-day-and-calendar"], board["id"])["topics"]
        self.assertTrue(any("8:15" in fact["statement"] for fact in topics[0]["facts"]), topics[0]["facts"])
        # Only names with every word, after the public places
        kinds = [place["kind"] for place in find_places(self.session, "Windham")]
        self.assertEqual((kinds[0], kinds[-1]), ("district", "reference_place"))
        self.assertNotIn("reference_place", [place["kind"] for place in find_places(self.session, "Windham Middle")])
        # Claude reads them without a page, and an answer can't link one
        lookup = reply("tool_use", tool_use("t1", "find_places", {"query": "Windham Woods School"}))
        answer, client = self.run_with([lookup, plain("Windham Woods School is a private school.")], "What is Windham Woods School?")
        self.assertIn("reference_place", client.requests[1]["messages"][-1]["content"][0]["content"])

    def test_charter_schools_are_found_and_ranked_without_a_district(self):
        from app.service.internal.ask.data_tools import find_places, rank_schools
        found = find_places(self.session, "Virtual Learning Academy")
        vlacs = [place for place in found if place["kind"] == "school" and place["name"].startswith("Virtual Learning Academy")]
        self.assertEqual(len(vlacs), 2, found)
        self.assertTrue(all("district_id" not in place and place["type"].startswith("public charter school") for place in vlacs), vlacs)
        # Ranked with the other schools statewide, though not in a district's ranking
        ranking = rank_schools(self.session, "students", "highest", "all")["datasets"][0]
        self.assertIn("Charter school", [row[1] for row in ranking["rows"]])
        self.assertIn("charter", ranking["note"])
        concord = rank_schools(self.session, "students", "highest", "all", 111)["datasets"][0]
        self.assertNotIn("Charter school", [row[1] for row in concord["rows"]])
        # A charter school has no district's staff to fall back on
        with self.assertRaisesRegex(DataToolError, "charter"):
            get_data(self.session, "staff", "school", vlacs[0]["id"])

    def test_a_charter_schools_finances_come_from_its_boards_own_report(self):
        from app.service.internal.ask.data_tools import compare_places
        # Next Charter School (29105), whose board (740) files the report
        found = get_data(self.session, "spending", "school", 29105)
        self.assertEqual(found["place"], "Next Charter School")
        datasets = {d["key"] or d["title"]: d for d in found["datasets"]}
        self.assertNotIn("cost", datasets)  # the state figures no cost per student for charter schools
        revenue = {row[0]: row for row in datasets["revenue"]["rows"]}
        self.assertEqual(revenue["2025-26"][5], 2069501)
        balance = get_data(self.session, "balance_sheet", "school", 29105)["datasets"]
        self.assertEqual(balance[0]["rows"][-1][:1] + balance[0]["rows"][-1][3:4], ["2025-26", 948470])
        for dataset in [*found["datasets"], *balance]:
            # Not on a page of the site, so the state's reports are the source
            self.assertIsNone(dataset["page"])
            self.assertEqual(dataset["source"]["site"], "my.doe.nh.gov")
            self.assertIn("every school under its charter", dataset["note"])
        self.assertNotIn("mostly property taxes", datasets["revenue"]["note"])
        beside = compare_places(self.session, "spending", [{"level": "school", "id": 29105}, {"level": "district", "id": 111}])
        self.assertEqual(beside["places"], ["Next Charter School", "Concord"])
        # A district's school still has none of its own
        with self.assertRaisesRegex(DataToolError, "district"):
            get_data(self.session, "spending", "school", 20240)

    def test_a_new_school_has_no_figures_yet_and_says_when_it_opened(self):
        from app.service.internal.ask.data_tools import find_places
        breakthrough = next(place for place in find_places(self.session, "Breakthrough") if place["id"] == 29300)
        self.assertEqual((breakthrough["opened"], breakthrough["no_figures_yet"]), ("2026-09-01", ["enrollment", "test_scores", "graduation", "safety"]))
        with self.assertRaisesRegex(DataToolError, "opened on 2026-09-01, after the latest test results"):
            get_data(self.session, "test_scores", "school", 29300)

    def test_money_figures_add_up_and_inflation_matches_the_site(self):
        from app.service.internal.ask.data_tools import in_dollars_of
        datasets = {d["key"] or d["title"]: d for d in get_data(self.session, "spending", "district", 111)["datasets"]}
        lines = datasets["Spending by line, Concord"]
        categories = {row[0]: row for row in datasets["categories"]["rows"]}
        for row in lines["rows"]:
            # The lines add up to the category total (to rounding)
            self.assertAlmostEqual(sum(row[1:]), categories[row[0]][5], delta=len(row))
        for row in datasets["revenue"]["rows"]:
            self.assertAlmostEqual(sum(row[1:5]), row[5], delta=4)
        # The site's CPI: 2022-23 to 2025-26 is 304.7 to 333.5
        self.assertEqual(in_dollars_of(100000, 2023, 2026), round(100000 * 333.5 / 304.7))
        self.assertEqual(in_dollars_of(100000, 2026, 2026), 100000)

    def test_efa_counts_districts_and_estimates_cost_from_the_aid_table(self):
        for level, place_id in (("state", None), ("district", 575)):
            students, aid = get_data(self.session, "efa", level, place_id)["datasets"][:2]
            latest = students["rows"][-1]
            self.assertEqual(latest[1], aid["rows"][0][1])  # the base amount's students are the EFA students
            self.assertEqual(latest[4], sum(row[3] for row in aid["rows"]))
        with self.assertRaises(DataToolError):
            get_data(self.session, "efa", "school", 22510)

    def test_naep_follows_naeps_own_tests_and_keeps_groups_to_new_hampshire_and_the_nation(self):
        from app.service.internal.ask.national_tools import naep_results
        trend, against_places, against_years = naep_results(self.session, "math", 8, "average_score", ["NH", "MA", "US"], "All students")["datasets"]
        self.assertEqual(trend["columns"], ["Year", "New Hampshire", "Massachusetts", "United States"])
        self.assertEqual(trend["rows"][-1], ["2024", 280, 283, 272])
        # Against every state at once, Massachusetts isn't significantly higher in 2024; the nation is tested on its own
        self.assertEqual(against_places["rows"][-1], ["2024", "not significantly different", "higher"])
        self.assertEqual(len(against_places["rows"]), len(trend["rows"]))
        # Every place's latest year is tested against its earlier years
        self.assertEqual(against_years["columns"][1:], ["New Hampshire in 2024 is", "Massachusetts in 2024 is", "United States in 2024 is"])
        self.assertTrue(all(row[0] < "2024" for row in against_years["rows"]))
        self.assertIsNone(trend["page"])
        ranking = naep_results(self.session, "reading", 4, "at_or_above_proficient", [], "All students")["datasets"][0]
        self.assertEqual(len(ranking["rows"]), 52)  # the states, DC and the nation
        with self.assertRaises(DataToolError):
            naep_results(self.session, "math", 4, "average_score", ["MA"], "Female")

    def test_school_revenue_by_state_is_per_pupil_with_shares_by_source(self):
        from app.service.internal.ask.national_tools import state_school_revenue
        trend, by_source, categories = state_school_revenue(self.session, ["NH", "US"], "per_pupil", "total")["datasets"]
        self.assertEqual(trend["rows"][-1][:2], ["2023-24", 25828.63])
        self.assertEqual(by_source["rows"][0][5:8], [8.26, 28.35, 63.39])  # federal, state and local shares
        self.assertIn("Federal: Title I", [row[0] for row in categories["rows"]])
        with self.assertRaises(DataToolError):
            state_school_revenue(self.session, ["NH"], "share_of_total", "total")

    def test_answers_from_national_data_link_no_site_page(self):
        from app.service.internal.ask.national_tools import state_school_revenue
        registry = DatasetRegistry()
        registry.add(state_school_revenue(self.session, ["NH"], "per_pupil", "local"))
        answer = build_answer({"status": "answered", "answer": ["New Hampshire's local revenue per pupil..."], "references": []}, registry)
        self.assertEqual(answer["references"], [])
        self.assertNotIn(None, registry.pages)

    def test_question_two_gives_each_district_s_vote_and_names_its_source(self):
        from app.service.internal.ask.data_tools import compare_places, find_places, rank_districts
        fall_mountain = next(place["id"] for place in find_places(self.session, "Fall Mountain") if place["kind"] == "district")
        district = get_data(self.session, "question_two", "district", fall_mountain)["datasets"][0]
        self.assertEqual(district["rows"], [["2026", 3160, 2092, 60.2, "Yes", "No"]])
        self.assertIsNone(district["page"])
        self.assertEqual(district["source"]["site"], "wmur.com")
        summary, by_district, by_sau = get_data(self.session, "question_two", "state")["datasets"]
        self.assertEqual(summary["rows"], [["School tax cap (school districts)", 179, 93, 86, "No"], ["SAU spending cap (SAUs)", 107, 60, 47, "No"]])
        self.assertEqual(len(by_sau["rows"]), 107)
        self.assertIn("no total for SAU 90", by_sau["note"])
        # A district's SAU and towns: Fall Mountain is SAU 60 on its own
        sau, towns = get_data(self.session, "question_two", "district", fall_mountain)["datasets"][1:]
        self.assertEqual(sau["rows"], [["2026", 3160, 2092, 60.2, "Yes", "No"]])
        self.assertEqual(sum(row[1] for row in towns["rows"]), 3160)
        # The part of Concord in Merrimack Valley is the district's total less its other towns
        merrimack_valley = next(place["id"] for place in find_places(self.session, "Merrimack Valley") if place["kind"] == "district")
        towns = get_data(self.session, "question_two", "district", merrimack_valley)["datasets"][-1]
        self.assertIn(["Concord (the part in Merrimack Valley)", 1130, 1013, 52.7], towns["rows"])
        shares = [row[3] for row in by_district["rows"]]
        self.assertEqual(len(shares), 179)
        self.assertEqual(shares, sorted(shares, reverse=True))
        self.assertTrue(all((row[3] >= 60) == (row[4] == "Yes") for row in by_district["rows"]))
        for level, place_id in (("school", 22510), ("district", 999)):  # a school, and an academy, which didn't vote
            with self.assertRaises(DataToolError):
                get_data(self.session, "question_two", level, place_id)
        ranking = rank_districts(self.session, "question_two_yes_share", "highest")
        self.assertEqual([row[1] for row in ranking["datasets"][0]["rows"]], shares)
        self.assertEqual(ranking["districts"], [])  # no site page to link
        compared = compare_places(self.session, "question_two", [{"level": "district", "id": 111}, {"level": "district", "id": fall_mountain}])
        self.assertEqual(compared["datasets"][0]["columns"], ["Election", "Concord", "Fall Mountain Regional"])
        self.assertTrue(all(item["source"]["site"] == "wmur.com" for item in compared["datasets"]))
        # An answer showing the results links WMUR's page as its source, and no site page
        registry = DatasetRegistry()
        registry.add({"datasets": [district]})
        answer = build_answer({"status": "answered", "answer": ["..."], "references": [],
                               "tables": [{"dataset": "d1", "title": "Question 2", "columns": ["Yes share"]}]}, registry)
        self.assertEqual(answer["references"], [])
        self.assertEqual([source["site"] for source in answer["sources"]], ["wmur.com"])

    def test_child_care_adds_up_a_districts_towns_with_each_program(self):
        from app.service.internal.ask.data_tools import compare_places, find_places
        totals, programs, contacts, rates, sau = get_data(self.session, "child_care", "district", 113)["datasets"]  # Conway
        self.assertEqual(totals["rows"][0][:4], ["2026-11-13", 10, 10, 483])
        self.assertIsNone(totals["page"])
        self.assertTrue(all(item["source"]["site"] == "new-hampshire.my.site.com" for item in (totals, programs, contacts, rates, sau)))
        self.assertEqual(sum(row[3] for row in programs["rows"]), 483)
        self.assertIn(["Vaughan Learning Center", "Conway (North Conway)", "Licensed group program", 120, 8, 22, "6 weeks to 12 years"],
                      [row[:7] for row in programs["rows"]])
        self.assertEqual([row[0] for row in programs["rows"] if row[2] == "Licensed family home"], ["Little Busy Bodies Educational Child Care"])
        self.assertTrue({row[0] for row in rates["rows"]} <= {row[0] for row in programs["rows"]})
        # How to reach each one, as the search lists it, without an email the program hides on its page
        self.assertEqual([row[0] for row in contacts["rows"]], [row[0] for row in programs["rows"]])
        self.assertTrue(all(row[2] and row[3] for row in contacts["rows"]))
        with Session(engine) as session:
            hidden = {name for name, in session.exec(text(
                "SELECT name FROM child_care_program WHERE email_hidden AND town_id_fk = (SELECT id FROM town WHERE name = 'Conway')"))}
        self.assertTrue(hidden)
        self.assertTrue(all(row[4] is None for row in contacts["rows"] if row[0] in hidden))
        # The other towns in SAU 9, none of which has a program
        self.assertEqual(sorted(row[0] for row in sau["rows"]), ["Albany", "Bartlett", "Chatham", "Eaton", "Hart's Location", "Jackson"])
        self.assertTrue(all(row[1] == 0 for row in sau["rows"]))
        # A district with none gets zeros, and its SAU's towns, Conway first
        jackson, nearby = get_data(self.session, "child_care", "district", 271)["datasets"]
        self.assertEqual(jackson["rows"][0][:4], ["2026-11-13", 0, 0, 0])
        self.assertEqual(nearby["rows"][0][:3], ["Conway", 10, 483])
        # A district of several towns, by town
        wentworth = next(place["id"] for place in find_places(self.session, "Governor Wentworth") if place["kind"] == "district")
        totals, by_town = get_data(self.session, "child_care", "district", wentworth)["datasets"][:2]
        self.assertGreater(len(by_town["rows"]), 1)
        self.assertEqual(sum(row[2] for row in by_town["rows"]), totals["rows"][0][3])
        # Statewide: by county, and listed weekly rates
        state, counties, weekly = get_data(self.session, "child_care", "state")["datasets"]
        self.assertEqual(sum(row[2] for row in counties["rows"]), state["rows"][0][3])
        self.assertTrue(all(row[3] <= row[2] <= row[4] for row in weekly["rows"]))
        with self.assertRaises(DataToolError):
            get_data(self.session, "child_care", "school", 22510)
        compared = compare_places(self.session, "child_care", [{"level": "district", "id": 113}, {"level": "state", "id": None}])
        self.assertEqual(compared["datasets"][-1]["rows"][0][:2], ["Conway", 483])

    def test_census_gives_each_estimate_with_its_margin_and_a_fair_comparison(self):
        from app.service.inflation import in_dollars_of
        from app.service.internal.ask.data_tools import compare_places, find_places
        counts, shares, dollars, other = get_data(self.session, "census", "district", 271)["datasets"]  # Jackson
        self.assertEqual(counts["rows"][0][:7], ["Population", 897, 188, "High", 891, 6, "No"])
        self.assertEqual(counts["columns"][1:5], ["2020-2024", "Margin of error (±)", "Reliability", "2015-2019"])
        self.assertIsNone(counts["page"])
        self.assertEqual(counts["source"]["site"], "census.gov")
        self.assertEqual((counts["unit"], shares["unit"], dollars["unit"]), ("count", "percent", "dollars"))
        # 2015-2019 dollars are shown in 2024 dollars, and the change is tested against both margins
        income = next(row for row in dollars["rows"] if row[0] == "Median household income")
        self.assertEqual(dollars["columns"][4], "2015-2019 in 2024 dollars")
        self.assertEqual(income[:7], ["Median household income", 117986, 46020, "Use with caution", in_dollars_of(66339, 2019, 2024),
                                      117986 - in_dollars_of(66339, 2019, 2024), "No"])
        self.assertEqual(len(counts["rows"]) + len(shares["rows"]) + len(dollars["rows"]) + len(other["rows"]), 40)
        # A district of several towns, by town, naming its less reliable figures
        wentworth = next(place["id"] for place in find_places(self.session, "Governor Wentworth") if place["kind"] == "district")
        by_town = get_data(self.session, "census", "district", wentworth)["datasets"][-1]
        self.assertGreater(len(by_town["rows"]), 1)
        self.assertEqual(by_town["units"]["Median household income"], "dollars")
        self.assertTrue(any(row[-1] and "(low)" in row[-1] for row in by_town["rows"]))
        # The state, an academy the Census doesn't map, and a school
        self.assertEqual(get_data(self.session, "census", "state")["datasets"][0]["rows"][0][:4], ["Population", 1394868, 0, "High"])
        self.assertEqual(get_data(self.session, "census", "district", 999)["datasets"], [])
        with self.assertRaises(DataToolError):
            get_data(self.session, "census", "school", 22510)
        # Places side by side, each estimate with its margin
        compared = compare_places(self.session, "census", [{"level": "district", "id": 271}, {"level": "district", "id": 113}])
        self.assertEqual(compared["datasets"][0]["columns"], ["Measure", "Jackson", "Jackson ±", "Conway", "Conway ±"])
        self.assertEqual(compared["datasets"][0]["rows"][0], ["Population", 897, 188, 10141, 52])
        self.assertIn("Jackson: Children under 18 (low)", compared["datasets"][0]["note"])

    def test_adequacy_aid_gives_each_years_grant_and_the_towns_calculation(self):
        from app.service.internal.ask.data_tools import compare_places, find_places
        totals, calculation, rates = get_data(self.session, "adequacy_aid", "district", 5)["datasets"]  # Albany
        self.assertEqual(totals["rows"][-1], ["FY2027", "2026-27", "Estimate (October 1, 2026)", 355335, 226168, 581503, None])
        self.assertEqual([row[0] for row in totals["rows"]], [f"FY{year}" for year in range(2020, 2028)])
        self.assertIsNone(totals["page"])
        self.assertEqual(totals["source"]["site"], "education.nh.gov")
        # The calculation adds up: the cost less SWEPT is the preliminary grant, and hold-harmless grants make the adequacy grant
        columns = calculation["columns"]
        fy2027 = dict(zip(columns, calculation["rows"][-1]))
        self.assertEqual(fy2027["Cost of an adequate education"] - fy2027["SWEPT"], fy2027["Preliminary grant"])
        self.assertAlmostEqual(fy2027["Preliminary grant"] + fy2027["Hold-harmless grants"], fy2027["Adequacy grant"], delta=1)
        self.assertEqual(calculation["units"]["Resident students"], "count")
        self.assertEqual(rates["rows"][-1][:2], ["FY2027", 4351.0])
        # A town whose SWEPT is more than its cost gets no grant and keeps its SWEPT
        jackson = get_data(self.session, "adequacy_aid", "district", 271)["datasets"][0]
        self.assertEqual(jackson["rows"][-2][3:6], [0, 901559, 901559])
        # A district of several towns: each town's latest two years
        wentworth = next(place["id"] for place in find_places(self.session, "Governor Wentworth") if place["kind"] == "district")
        by_town = get_data(self.session, "adequacy_aid", "district", wentworth)["datasets"][1]
        self.assertEqual(by_town["columns"][:2], ["Town", "Fiscal year"])
        self.assertEqual({row[1] for row in by_town["rows"]}, {"FY2026", "FY2027"})
        state = get_data(self.session, "adequacy_aid", "state")["datasets"][0]
        self.assertEqual(state["rows"][-2][-2:], [204, 34])  # FY2026: towns with a grant, towns whose SWEPT is more than their cost
        with self.assertRaises(DataToolError):
            get_data(self.session, "adequacy_aid", "school", 22510)
        compared = compare_places(self.session, "adequacy_aid", [{"level": "district", "id": 5}, {"level": "district", "id": 113}])
        self.assertEqual(compared["datasets"][0]["columns"], ["Fiscal year", "Albany", "Conway"])

    def test_special_education_aid_gives_each_year_and_never_a_student_count(self):
        from app.service.internal.ask.data_tools import compare_places
        conway, rules = get_data(self.session, "special_education_aid", "district", 113)["datasets"]
        columns = conway["columns"]
        fy2026 = dict(zip(columns, conway["rows"][-1]))
        self.assertEqual((fy2026["Fiscal year"], fy2026["Costs from"], fy2026["Total cost"], fy2026["Aid paid"]), ("FY2026", "2024-25", 406452, 131604))
        self.assertEqual(fy2026["Paid by the district below the threshold"] + fy2026["Costs above the threshold"], fy2026["Total cost"])
        self.assertNotIn("Students reported", columns)
        # Conway isn't in the DOE's FY2023 and FY2024 lists: no aid, and the note says why
        self.assertEqual(dict(zip(columns, conway["rows"][2]))["In the DOE's list"], "No")
        self.assertIn("Not in the DOE's list in FY2023, FY2024", conway["note"])
        self.assertEqual(conway["source"]["site"], "education.nh.gov")
        self.assertEqual(rules["rows"][-1][:5], ["FY2026", "2024-25", 21519.91, 75319.68, "80% from 3.5 to 10 times; 100% over 10 times"])
        freedom = get_data(self.session, "special_education_aid", "district", 187)["datasets"][0]
        self.assertTrue(all(row[2] == "No" and row[8] == 0 for row in freedom["rows"]))
        state, _, top = get_data(self.session, "special_education_aid", "state")["datasets"]
        self.assertEqual(state["rows"][-1][-1], 49917000)
        self.assertEqual(len(top["rows"]), 10)
        compared = compare_places(self.session, "special_education_aid", [{"level": "district", "id": 113}, {"level": "district", "id": 333}])
        self.assertEqual(compared["datasets"][0]["rows"][-1], ["FY2026", 131604, 46067])

    def test_property_tax_gives_each_towns_rates_and_school_taxes_by_tax_year(self):
        from app.service.internal.ask.ask_service import TOOLS
        from app.service.internal.ask.data_tools import compare_places, find_places
        rates, taxes, ranks = get_data(self.session, "property_tax", "district", 113)["datasets"]  # Conway
        self.assertEqual(rates["columns"][:6], ["Tax year", "Municipal", "County", "Local school", "State education", "Total"])
        self.assertEqual(rates["rows"][-2], ["2025", 2.5, 0.81, 7.12, 1.11, 11.54, 71.3, 83.72, 9.61, "2025-12-03"])
        # The newest rates come before that year's equalization ratio, and before the DOE's school taxes: ranks stay on 2025
        self.assertEqual(rates["rows"][-1], ["2026", 3.52, 0.93, 6.63, 1.15, 12.23, 63.6, None, None, "2026-12-15"])
        self.assertEqual([row[0] for row in rates["rows"]], [str(year) for year in range(2014, 2027)])
        self.assertEqual((rates["unit"], rates["units"]["Equalization ratio"], rates["source"]["site"]), ("rate", "percent", "revenue.nh.gov"))
        # The DOE's dollars from 2011, and its rates on equalized value
        self.assertEqual(taxes["rows"][0][:3], ["2011", 12094168, 3475856])
        self.assertEqual(dict(zip(taxes["columns"], taxes["rows"][-1]))["Local school rate on equalized value"], 5.94)
        self.assertEqual((taxes["units"]["Local school tax"], taxes["units"]["Total rate on equalized value"]), ("dollars", "rate"))
        self.assertEqual(taxes["source"]["site"], "education.nh.gov")
        self.assertEqual(ranks["rows"], [["Conway", 9.61, 194, 5.94, 175], ["Median NH town", 14.16, None, 8.2, None]])
        # A cooperative its towns' own districts also tax for: each town by year, and the part that goes to it
        souhegan = {d["title"].split(" by ")[0]: d for d in get_data(self.session, "property_tax", "district", 493)["datasets"]}
        latest = souhegan["Property tax rates and school taxes"]
        self.assertEqual([row[0] for row in latest["rows"]], ["Amherst", "Mont Vernon"])
        self.assertEqual(dict(zip(latest["columns"], latest["rows"][0]))["Part to a cooperative"], 13720641)
        self.assertEqual(souhegan["Local school tax to the cooperative"]["rows"][-1], ["2025", 13720641, 2566547])
        self.assertEqual(souhegan["Total tax rate"]["columns"], ["Tax year", "Amherst", "Mont Vernon"])
        wentworth = next(place["id"] for place in find_places(self.session, "Governor Wentworth") if place["kind"] == "district")
        self.assertEqual(len(get_data(self.session, "property_tax", "district", wentworth)["datasets"][0]["rows"]), 6)
        # The state: every town's taxes added up, the median town and the highest and lowest full value rates
        totals, medians, extremes = get_data(self.session, "property_tax", "state")["datasets"]
        self.assertEqual(totals["rows"][-1][:3], ["2025", 2790208188, 363426434])
        self.assertEqual(totals["rows"][-1][-1], 237)
        self.assertEqual(medians["rows"][-1][-2:], [14.16, 8.2])
        self.assertEqual((len(extremes["rows"]), extremes["rows"][0][:3]), (20, ["Berlin", 1, 26.24]))
        with self.assertRaises(DataToolError):
            get_data(self.session, "property_tax", "school", 22510)
        # Towns side by side with the median town, and by year; Census comparisons are offered too
        compared = compare_places(self.session, "property_tax", [{"level": "district", "id": 113}, {"level": "state", "id": None}])["datasets"]
        self.assertEqual([row[0] for row in compared[0]["rows"]], ["Conway", "Median NH town"])
        self.assertEqual(compared[1]["columns"], ["Tax year", "Conway", "Median NH town"])
        self.assertEqual(compared[1]["rows"][-1], ["2025", 9.61, 14.16])
        compare_topics = next(tool for tool in TOOLS if tool["name"] == "compare_places")["input_schema"]["properties"]["topic"]["enum"]
        self.assertTrue({"census", "property_tax"} <= set(compare_topics))

    def test_safety_has_serious_incidents_restraints_and_bullying_by_kind(self):
        datasets = {d["key"] or d["title"].split(",")[0]: d for d in get_data(self.session, "safety", "state")["datasets"]}
        self.assertIn(["2021-22", 1416], [row[:2] for row in datasets["restraint"]["rows"]])
        incidents, kinds = datasets["incidents"], datasets["Serious safety incidents by kind"]
        self.assertTrue(all(row[1] + row[2] == row[3] for row in incidents["rows"]))
        # The kinds add up to each year's total
        totals = {row[0]: row[3] for row in incidents["rows"]}
        for index, year in enumerate(kinds["columns"][1:], start=1):
            self.assertEqual(sum(row[index] for row in kinds["rows"]), totals[year])
        for title in ("Confirmed bullying incidents by what they were based on", "Confirmed bullying incidents by what they involved",
                      "Incidents that led to a suspension"):
            self.assertIn(title, datasets)
        school = [d["title"] for d in get_data(self.session, "safety", "school", 22510)["datasets"]]
        self.assertIn("Restraints and seclusions, Portsmouth Middle School", school)

    def test_students_by_grade_add_up_and_include_students_with_disabilities(self):
        for level, place_id in (("state", None), ("district", 111), ("school", 22510)):
            datasets = {d["key"] or d["title"]: d for d in get_data(self.session, "enrollment", level, place_id)["datasets"]}
            students = {row[0]: row[1] for row in datasets["students"]["rows"]}
            for row in datasets["grades"]["rows"]:
                self.assertEqual(sum(value or 0 for value in row[1:]), students[row[0]], (level, row[0]))
            latest = next(d for d in datasets.values() if d["title"].startswith("Students by grade, "))
            self.assertEqual(latest["rows"][-1][:2], ["All grades", students[latest["title"].split(", ")[1]]])
            self.assertTrue(datasets["disabilities"]["rows"])
        concord = {d["key"]: d for d in get_data(self.session, "enrollment", "district", 111)["datasets"] if d["key"]}
        self.assertIn(["2022-23", 19.8], concord["disabilities"]["rows"])

    def test_teacher_degrees_leave_out_years_that_count_too_many_teachers(self):
        degrees = next(d for d in get_data(self.session, "staff", "district", 111)["datasets"] if d["key"] == "degrees")
        # Concord's degree counts for 2014-15 to 2020-21 add up to far more teachers than it had
        self.assertEqual([row[0] for row in degrees["rows"]], ["2022-23", "2023-24", "2024-25", "2025-26"])
        for row in degrees["rows"]:
            self.assertAlmostEqual(row[-1], 100 * (row[2] + row[3]) / sum(row[1:5]), delta=0.1)

    def test_balance_sheets_add_up_and_are_for_districts_only(self):
        trend, lines = get_data(self.session, "balance_sheet", "district", 111)["datasets"]
        for row in trend["rows"]:
            self.assertAlmostEqual(row[4] - row[5], row[3], delta=2)  # assets less liabilities is the fund balance
        self.assertEqual(trend["rows"][-1][:2], ["2025-26", 1707302])
        self.assertIn(["Unassigned Fund Balance", "Fund balance: Unassigned", 1707302, 2800000], lines["rows"])
        self.assertEqual(lines["page"], "/district/111/financials/balance-sheet")
        for level, place_id in (("state", None), ("school", 22510)):
            with self.assertRaises(DataToolError):
                get_data(self.session, "balance_sheet", level, place_id)

    def test_schools_rank_by_level_or_district_and_can_be_linked(self):
        from app.service.internal.ask.data_tools import rank_schools
        ranking = rank_schools(self.session, "math_proficiency", "highest", "elementary")["datasets"][0]
        # The state's ">90%" ranks above every percentage it reports
        order = [{">90%": 90.5, "<10%": 9.5}.get(row[3], row[3]) for row in ranking["rows"]]
        self.assertEqual(order, sorted(order, reverse=True))
        self.assertFalse(any(row[2].endswith(("Grade 9", "Grade 10", "Grade 11", "Grade 12")) for row in ranking["rows"]))
        high = rank_schools(self.session, "graduation_rate", "lowest", "high")["datasets"][0]
        self.assertTrue(all(row[2].endswith("Grade 12") for row in high["rows"]))
        with self.assertRaises(DataToolError):
            rank_schools(self.session, "cost_per_student", "highest", "all")
        # Not a strict tool, so it checks the order itself rather than sorting the wrong way
        with self.assertRaises(DataToolError):
            rank_schools(self.session, "students", "descending", "all")
        # Ranked through the Ask: every school ranked can be linked to
        from app.service.internal.ask.data_tools import list_schools
        concord_high = next(school["page"] for school in list_schools(self.session, 111) if school["name"] == "Concord High School") + "/enrollment"
        answer, client = self.run_with([
            reply("tool_use", tool_use("t1", "rank_schools", {"measure": "students", "order": "highest", "level": "all", "district_id": 111})),
            final({
                "status": "answered", "answer": ["Concord High School is the largest."], "charts": [], "tables": [], "follow_ups": [],
                "references": [{"label": "Concord High School: Enrollment", "path": concord_high}],
            }),
        ], "Which Concord school has the most students?")
        rows = json.loads(client.requests[1]["messages"][-1]["content"][0]["content"])["datasets"][0]["rows"]
        self.assertEqual(rows[0][:2], ["Concord High School", "Concord"])
        self.assertTrue(all(row[1] == "Concord" for row in rows))
        self.assertEqual(answer["references"][0]["path"], concord_high)

    def test_data_tools_check_places(self):
        with self.assertRaises(DataToolError):
            get_data(self.session, "staff", "school", 27010)
        with self.assertRaises(DataToolError):
            get_data(self.session, "graduation", "district", None)


if __name__ == "__main__":
    unittest.main()
