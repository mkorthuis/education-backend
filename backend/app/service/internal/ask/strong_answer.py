"""
Take More Time with the stronger model. The usual model, which costs a fraction as much, does the
looking up; the stronger one writes the answer from the facts and datasets that fit the question best,
and can ask for one more search. Given every tool and every fact itself, it costs several times more.
"""
import json
import logging
import math
import re
import time
from collections import Counter
from typing import Callable, Dict, List, Optional

import anthropic
from sqlmodel import Session

from app.core.config import settings
from app.service.internal.ask import ask_service
from app.service.internal.ask.data_tools import DataToolError
from app.service.internal.ask.gather import found_for
from app.service.internal.ask.reference_tools import FACT_PREFIX, closest_facts, search_facts

logger = logging.getLogger(__name__)

# Seconds, leaving the usual model time to answer before the browser stops waiting if this one can't
TIME_LIMIT = 45
MAX_GATHER_ROUNDS = 4
MAX_FACTS = 45
MAX_DATA = 16000  # characters of datasets and places
MAX_ROWS = 30  # of a dataset: the latest years, or the top of a list
MAX_SEARCH_FACTS = 12
MAX_SEARCHES = 2

READY = {
    "name": "ready_to_answer",
    "description": "Call this when <found> and the tool results already hold everything the question needs. Call it alone.",
    "input_schema": {"type": "object", "properties": {}, "additionalProperties": False},
}
GATHER = """
<step>First, only decide what to look up. Read the question: which place or places is it about, and what does it ask for? <found> holds only the facts and figures of the page it was asked from. If the question needs anything else, call those tools now, all at once: a ranking (rank_districts; rank_schools with district_id null, unless it asks only about "our" schools), another district, town or a school (find_places, then get_data or compare_places), the state's figures (get_data with level state, or compare_places), other states (naep_results, state_school_revenue), or a law, right, deadline, definition or program (look_up_reference). A question about every district, "which districts" or "which schools" is about the whole state, not this page's district. If <found> already covers it, call ready_to_answer.</step>"""
SEARCH = {
    "name": "search_facts",
    "description": (
        "Search this site's cited facts by a few words when the material lacks something the question needs. Give the district_id "
        f"of the place it's about, or null to search every place and the statewide rules. Returns the {MAX_SEARCH_FACTS} best "
        f"matches. At most {MAX_SEARCHES} searches, sent together."
    ),
    "input_schema": {
        "type": "object",
        "properties": {"words": {"type": "string"}, "district_id": {"type": ["integer", "null"]}},
        "required": ["words", "district_id"],
        "additionalProperties": False,
    },
}

# The instructions the writer does without: how to use the lookup tools, and the topics a question doesn't touch
TOOL_RULES = (
    "- A school, program or center", "- Topics:", "- To compare a few places", "- <found>", "- Before saying the site",
    "- When a question is about a budget", "- Public charter schools", "- A school that opened",
)
TOPIC_RULES = {
    "- Child care:": r"child ?care|day ?care|head start|preschool|pre-k|infant",
    "- Census:": r"census|population|income|poverty|housing|broadband",
    "- How New Hampshire compares": r"other states|nation|massachusetts|vermont|maine|naep|country",
    "- Special education aid:": r"special education|disab|\biep",
    "- State adequacy aid:": r"\baid\b|adequacy|swept|grant",
    "- Property tax:": r"tax|valuation|levy|assess",
}
LOOKUP_RULE = "Look up any named district, school or town with find_places first, then call get_data for each topic and place you need."
YEAR = re.compile(r"^\D*(?:19|20)?\d{2}(?:\D|\d{2}\b|$)")


def writer_prompt(question: str) -> str:
    lines = []
    for line in ask_service.FULL_PROMPT.split("\n"):
        touches = next((words for start, words in TOPIC_RULES.items() if line.startswith(start)), None)
        if line.startswith(TOOL_RULES) or (touches and not re.search(touches, question, re.IGNORECASE)):
            continue
        lines.append(line)
    return "\n".join(lines).replace(LOOKUP_RULE, "<material> holds what was looked up for the question, and counts as tool results.")


def _add(usage: Dict[str, int], response) -> None:
    for name in usage:
        usage[name] += getattr(response.usage, name, 0) or 0


def _usage() -> Dict[str, int]:
    return dict.fromkeys(["input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"], 0)


def _ranking_input(name: str, tool_input: dict, question: str, place: Optional[dict]) -> dict:
    """A ranking of schools asked for without "our", "here" or the district's name covers the state: the
    gathering step, which doesn't think first, tends to give the page's district for it."""
    if name != "rank_schools" or not place or not tool_input.get("district_id"):
        return tool_input
    named = re.escape(str(place.get("district") or place.get("name") or "").split(" ")[0])
    if re.search(rf"\b(our|ours|here|my|this (?:district|town|city|school|area)){f'|{named}' if named else ''}\b", question, re.IGNORECASE):
        return tool_input
    return {**tool_input, "district_id": None}


def _gather(session: Session, client, registry, question: str, place: Optional[dict], message: str, found: str, deadline: float, usage: Dict[str, int]) -> List[str]:
    """What the usual model looks up for the question, as the tools' own JSON, after what was already found."""
    messages: List[dict] = [{"role": "user", "content": message + found + GATHER}]
    results = found.split("\n")[2:-1] if found else []
    for _ in range(MAX_GATHER_ROUNDS):
        response = client.messages.create(
            model=settings.ASK_MODEL,
            max_tokens=1500,
            system=[{"type": "text", "text": ask_service.SYSTEM_PROMPT, "cache_control": {"type": "ephemeral"}}],
            tools=[*ask_service.all_tools(), READY],
            messages=messages,
            # Which lookups a question needs takes no thinking, and requiring a call keeps it from answering
            thinking={"type": "disabled"},
            tool_choice={"type": "any"},
            output_config={"effort": "low"},
            cache_control={"type": "ephemeral"},
            timeout=max(1.0, deadline - time.monotonic()),
        )
        _add(usage, response)
        calls = [block for block in response.content if block.type == "tool_use"]
        answers = []
        for call in calls:
            if call.name == READY["name"]:
                answers.append({"type": "tool_result", "tool_use_id": call.id, "content": "ok"})
                continue
            try:
                content, is_error = ask_service.run_tool(session, registry, call.name, _ranking_input(call.name, call.input, question, place)), False
                results.append(content)
            except DataToolError as error:
                content, is_error = str(error), True
            except Exception:
                logger.exception("Ask tool %s failed", call.name)
                content, is_error = "That data couldn't be loaded right now.", True
            answers.append({"type": "tool_result", "tool_use_id": call.id, "content": content, "is_error": is_error})
        messages += [{"role": "assistant", "content": response.content}, {"role": "user", "content": answers}]
        # Naming a place gives only its id: its figures are still to be looked up
        if not any(call.name == "find_places" for call in calls):
            break
    return results


def _rows(rows: List[list]) -> List[list]:
    """The rows worth reading of a long dataset: the latest of a list of years, the top of any other."""
    if len(rows) <= MAX_ROWS:
        return rows
    by_year = all(YEAR.match(str(row[0])) for row in rows[:5])
    return rows[-MAX_ROWS:] if by_year else rows[:MAX_ROWS]


def _words(text: str) -> set:
    """A text's words cut to their first letters, near enough to stems for ranking"""
    return {word[:6] for word in re.findall(r"[a-z0-9]{3,}", text.lower())}


def material(question: str, results: List[str]) -> str:
    """What the writer reads: the facts that fit the question best, once each, then datasets and places."""
    facts: Dict[str, dict] = {}
    data: List[str] = []
    for result in results:
        item = json.loads(result)
        if not isinstance(item, dict):
            data.append(result)
            continue
        for topic in item.get("topics", [item] if "facts" in item else []):
            for fact in topic.get("facts", []):
                facts.setdefault(fact["id"], fact)
            data += [json.dumps({**table, "rows": _rows(table["rows"])}) for table in topic.get("tables", [])[:2]]
        data += [json.dumps({**dataset, "rows": _rows(dataset["rows"]), "source": None}) for dataset in item.get("datasets", [])]
        pages = item.get("district_pages") or item.get("school_pages")
        if pages:
            data.append(json.dumps(pages[:10]))
    asked = _words(question)
    shared = {ident: _words(fact["statement"]) & asked for ident, fact in facts.items()}
    held_by = Counter(word for words in shared.values() for word in words)
    best = sorted(facts, key=lambda ident: -sum(math.log(1 + len(facts) / held_by[word]) for word in shared[ident])
                  / (1 + len(facts[ident]["statement"]) / 3000))[:MAX_FACTS]
    lines = [json.dumps({name: facts[ident].get(name) for name in ("id", "place", "as_of", "statement", "citation")}) for ident in best]
    room = MAX_DATA
    for line in dict.fromkeys(data):
        if len(line) <= room:
            lines.append(line)
            room -= len(line)
    return "\n".join(lines)


def _search(session: Session, registry, call, given: set) -> str:
    words, district_id = str(call.input.get("words") or ""), call.input.get("district_id")
    if isinstance(district_id, int) and not isinstance(district_id, bool):
        facts = closest_facts(session, district_id, words, MAX_SEARCH_FACTS, given)
    else:
        facts = search_facts(session, words, MAX_SEARCH_FACTS, given)
    given.update(int(fact["id"][len(FACT_PREFIX):]) for fact in facts)
    return "\n".join(json.dumps(fact) for fact in registry.add_facts(facts)["facts"]) or "Nothing found."


def strong_answer(session: Session, question: str, earlier: Optional[List[dict]] = None,
                  on_text: Optional[Callable[[List[str]], None]] = None, place: Optional[dict] = None) -> dict:
    """The stronger model's answer, built like any other; AskFailed if it can't give one, so the usual
    model can answer instead."""
    client = ask_service._anthropic()
    registry = ask_service.DatasetRegistry(question)
    if place:
        place = registry.add_places([place])[0]
    started = time.monotonic()
    deadline = started + TIME_LIMIT
    gathering, writing = _usage(), _usage()
    message = ask_service.question_message(question, earlier or [], place)
    try:
        found = found_for(session, registry, question, place)
        results = _gather(session, client, registry, question, place, message, found, deadline, gathering)
        looked_up = material(question, results)
        given = {int(ident) for ident in re.findall(rf'"id": "{FACT_PREFIX}(\d+)"', looked_up)}
        messages: List[dict] = [{"role": "user", "content": f"{message}\n<material>\n{looked_up}\n</material>"}]
        shown: List[str] = []
        for searching in (True, False):
            if time.monotonic() > deadline:
                raise ask_service.AskFailed("The question took too long")
            with client.messages.stream(
                model=settings.ASK_STRONG_MODEL,
                max_tokens=ask_service.MAX_TOKENS,
                system=writer_prompt(question),
                tools=[SEARCH],
                tool_choice={"type": "auto" if searching else "none"},
                messages=messages,
                thinking={"type": "adaptive"},
                output_config={"effort": settings.ASK_STRONG_EFFORT, "format": {"type": "json_schema", "schema": ask_service.OUTPUT_SCHEMA}},
                cache_control={"type": "ephemeral"},
                timeout=max(1.0, deadline - time.monotonic()),
            ) as stream:
                written = ""
                for event in stream:
                    if time.monotonic() > deadline:
                        raise ask_service.AskFailed("The question took too long")
                    if event.type != "text" or not on_text:
                        continue
                    written += event.text
                    paragraphs = ask_service.partial_answer(written)
                    if paragraphs != shown:
                        shown = paragraphs
                        on_text(paragraphs)
                response = stream.get_final_message()
            _add(writing, response)
            if response.stop_reason != "tool_use":
                break
            calls = [block for block in response.content if block.type == "tool_use"]
            messages += [{"role": "assistant", "content": response.content}, {"role": "user", "content": [
                {"type": "tool_result", "tool_use_id": call.id,
                 "content": _search(session, registry, call, given) if number < MAX_SEARCHES else "No more searches."}
                for number, call in enumerate(calls)]}]
        if response.stop_reason != "end_turn":
            raise ask_service.AskFailed(f"The answer stopped early ({response.stop_reason})")
        reply = json.loads(next((block.text for block in response.content if block.type == "text"), ""))
    except anthropic.APIError as error:
        raise ask_service.AskFailed("The AI service returned an error") from error
    except json.JSONDecodeError as error:
        raise ask_service.AskFailed("The answer wasn't in the expected form") from error
    answer = ask_service.build_answer(reply, registry)
    logger.info("Ask answered (Take More Time, stronger model): %s, %.1fs, gathering %s, writing %s",
                answer["status"], time.monotonic() - started, gathering, writing)
    return answer
