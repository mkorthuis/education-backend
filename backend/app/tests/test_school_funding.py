"""
Tests for cost per pupil from the DOE-25 forms and revenue by source, run against the local database after
`alembic upgrade head`:

    docker exec -w /app education-backend-backend-1 python -m unittest app.tests.test_school_funding -v
"""
import unittest

from sqlalchemy import text
from sqlmodel import Session

from app.core.db import engine
from app.etl import doe_form_cost_per_pupil, expenditure_tuition
from app.service.public.finance_service import finance_service
from app.service.public.school_funding_service import school_funding_service

CONWAY, CLAREMONT = 113, 101


def line(title, *levels):
    return (title, None, None, None, None, *levels)


class CostPerPupilParseTests(unittest.TestCase):
    ROWS = [
        line("AVE DAILY MEMBERSHIP", 9, 9, 9, 27),  # the form's own membership section, before the block
        line("    PER PUPIL COST", "ELEM", "MID/JH", "HIGH", "TOTAL"),
        line("AVE DAILY MEMBERSHIP", 100.5, None, 0, 100.5),
        line("  COST PER PUPIL", 20000.123, None, None, 20000.123),
        line("Adjustment to ADM", None, None, None, -0.5),
        line("Adjusted Cost per Pupil", 20100.456, None, 0, 20100.456),
    ]

    def test_the_adjusted_line_and_its_membership_are_read(self):
        self.assertEqual(doe_form_cost_per_pupil.parse(self.ROWS), [20100.46, None, None, 20100.46, 100.0])

    def test_a_form_without_students_has_none(self):
        self.assertIsNone(doe_form_cost_per_pupil.parse(self.ROWS[:2] + [line("AVE DAILY MEMBERSHIP", 0, 0, 0, 0),
                                                                    line("Adjusted Cost per Pupil", 0, 0, 0, 0)]))
        self.assertIsNone(doe_form_cost_per_pupil.parse(self.ROWS[:1]))


class TuitionParseTests(unittest.TestCase):
    def test_lines_with_tuition_are_read_by_program_and_school(self):
        blank = (None,) * 4
        rows = [
            ("Regular Program Tuition to LEAs within NH", *blank, 0, 1020387.0, 1432221.0, 2452608.0),
            ("Special Program Tuition to Private and Other Schools", *blank, 212731.09, 48227.05, 243149.82, 504107.96),
            ("Vocational Program Tuition to Private & Other Schools", *blank, None, None, 5.0, 5.0),
            ("Vocational Program Tuition to Public Academies/JMA *", *blank, None, None, None, None),
            ("TUITION", *blank, 1, 1, 1, 3)]
        self.assertEqual(expenditure_tuition.parse(rows), [
            ("regular", "nh_district", 2452608.0), ("special", "private_or_other", 504107.96), ("vocational", "private_or_other", 5.0)])

    def test_a_line_that_doesnt_add_up_or_isnt_known_stops_the_load(self):
        with self.assertRaisesRegex(ValueError, "add up"):
            expenditure_tuition.parse([("Regular Program Tuition to LEAs within NH", None, None, None, None, 1, 1, 1, 30)])
        with self.assertRaisesRegex(ValueError, "PAID_TO"):
            expenditure_tuition.parse([("Regular Program Tuition to the Moon", None, None, None, None, 1, 1, 1, 3)])


def reports(session, district):
    """A district's reports by year, the district by its id or name"""
    if isinstance(district, str):
        district = session.execute(text("SELECT id FROM district WHERE name = :name"), {"name": district}).scalar()
    return {report.doe_form.year: report for report in finance_service.get_financial_report(session, district_id=district)}


class SchoolFundingTests(unittest.TestCase):
    def test_a_report_has_the_tuition_it_paid(self):
        with Session(engine) as session:
            conway = reports(session, CONWAY)
            chatham, madison, holderness = (reports(session, name)[2026].tuition_paid for name in ("Chatham", "Madison", "Holderness"))
        self.assertEqual([(t.program, t.paid_to, round(t.amount)) for t in conway[2026].tuition_paid], [("special", "private_or_other", 504108)])
        # Chatham has no school, and its students go to Maine
        self.assertEqual(({t.paid_to for t in chatham}, round(sum(t.amount for t in chatham))), ({"out_of_state_district"}, 820709))
        self.assertEqual(round(sum(t.amount for t in madison if t.program == "regular")), 2452608)
        self.assertIsNotNone(holderness)
        # Not "none" for the years before those read
        self.assertEqual({year for year, report in conway.items() if report.tuition_paid is None}, {year for year in conway if year < 2016})

    def test_the_states_tuition_is_its_districts_together(self):
        with Session(engine) as session:
            states = {state.year: state for state in school_funding_service.get_state_reports(session)}
            total = session.execute(text("""
                SELECT SUM(t.amount) FROM expenditure_tuition t JOIN doe_form f ON f.id = t.doe_form_id_fk
                JOIN district d ON d.id = f.district_id_fk WHERE f.year = 2025 AND d.kind <> 'charter'
            """)).scalar()
        self.assertAlmostEqual(sum(t.amount for t in states[2025].tuition_paid), float(total), places=2)
        self.assertEqual({t.program for t in states[2025].tuition_paid}, {"regular", "special", "vocational"})
        self.assertEqual([year for year, state in states.items() if state.tuition_paid], list(range(2016, 2027)))

    def test_a_report_has_its_cost_per_pupil_until_the_state_publishes_it(self):
        with Session(engine) as session:
            conway = reports(session, CONWAY)
        self.assertEqual((conway[2026].cost_per_pupil.total, conway[2026].cost_per_pupil.adm_total), (28329.77, 1319.31))
        self.assertIsNone(conway[2025].cost_per_pupil)

    def test_the_state_is_school_districts_and_says_whose_forms_are_missing(self):
        with Session(engine) as session:
            [report] = school_funding_service.get_state_reports(session, year=2026)
            charters = session.execute(text("""
                SELECT COUNT(*) FROM doe_form_cost_per_pupil c JOIN doe_form f ON f.id = c.doe_form_id_fk
                JOIN district d ON d.id = f.district_id_fk WHERE f.year = 2026 AND d.kind = 'charter'
            """)).scalar()
            every = session.execute(text("""
                SELECT COUNT(*) FROM doe_form_cost_per_pupil c JOIN doe_form f ON f.id = c.doe_form_id_fk WHERE f.year = 2026
            """)).scalar()
        state = report.cost_per_pupil
        self.assertEqual(state.districts, every - charters)
        self.assertGreater(charters, 0)
        self.assertTrue(20000 < state.total < 28000)
        # Hill's is missing every year, so only its cost, which the state has for the year before, is missed
        self.assertTrue({"Claremont", "Hill", "Unity"} >= set(state.districts_missing) > set(report.districts_missing))
        self.assertIn("Unity", report.districts_missing)

    def test_revenue_is_one_of_three_sources(self):
        with Session(engine) as session:
            by_year = {year: report.revenue_sources for year, report in reports(session, CONWAY).items()}
            states = [state.revenue_sources for state in school_funding_service.get_state_reports(session)]
        for row in [*by_year.values(), *states]:
            self.assertAlmostEqual(row.property_tax + row.state_federal + row.other, row.total, places=1)
            self.assertLessEqual(row.swept, row.property_tax)
            self.assertLessEqual(row.building_aid, row.state_federal)
            self.assertLessEqual(row.tuition_from_districts, row.tuition)
            self.assertLessEqual(row.tuition + row.meal_sales + row.interest + row.gifts, row.other + 0.01)
        self.assertEqual(by_year[2026].property_tax, 23735207 + 3567733)
        self.assertEqual((by_year[2016].building_aid, by_year[2026].building_aid), (1060664.1, 0))

    def test_tuition_from_districts_is_told_from_families(self):
        # Milan's is Dummer's, for its younger students; New Castle's is from families
        with Session(engine) as session:
            milan, new_castle = (reports(session, name)[2026].revenue_sources for name in ("Milan", "New Castle"))
        self.assertEqual((milan.tuition, milan.tuition_from_districts), (271125.82, 271125.82))
        self.assertGreater(new_castle.tuition, 100000)
        self.assertEqual(new_castle.tuition_from_districts, 0)

    def test_the_states_shares_are_nheds_for_2025(self):
        with Session(engine) as session:
            state = school_funding_service.get_state_reports(session, year=2025)[0].revenue_sources
        shares = [round(100 * value / state.total, 1) for value in (state.property_tax, state.state_federal, state.other)]
        self.assertEqual(shares, [69.8, 24.6, 5.7])


if __name__ == "__main__":
    unittest.main()
