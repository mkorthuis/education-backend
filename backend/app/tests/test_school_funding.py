"""
Tests for cost per pupil from the DOE-25 forms and revenue by source, run against the local database after
`alembic upgrade head`:

    docker exec -w /app education-backend-backend-1 python -m unittest app.tests.test_school_funding -v
"""
import unittest

from sqlalchemy import text
from sqlmodel import Session

from app.core.db import engine
from app.etl import form_cost_per_pupil
from app.service.public.school_funding_service import school_funding_service

CONWAY, CLAREMONT = 113, 101


def line(title, *levels):
    return (title, None, None, None, None, *levels)


class FormCostPerPupilParseTests(unittest.TestCase):
    ROWS = [
        line("AVE DAILY MEMBERSHIP", 9, 9, 9, 27),  # the form's own membership section, before the block
        line("    PER PUPIL COST", "ELEM", "MID/JH", "HIGH", "TOTAL"),
        line("AVE DAILY MEMBERSHIP", 100.5, None, 0, 100.5),
        line("  COST PER PUPIL", 20000.123, None, None, 20000.123),
        line("Adjustment to ADM", None, None, None, -0.5),
        line("Adjusted Cost per Pupil", 20100.456, None, 0, 20100.456),
    ]

    def test_the_adjusted_line_and_its_membership_are_read(self):
        self.assertEqual(form_cost_per_pupil.parse(self.ROWS), [20100.46, None, None, 20100.46, 100.5, None, None, 100.0])

    def test_a_form_without_students_has_none(self):
        self.assertIsNone(form_cost_per_pupil.parse(self.ROWS[:2] + [line("AVE DAILY MEMBERSHIP", 0, 0, 0, 0),
                                                                    line("Adjusted Cost per Pupil", 0, 0, 0, 0)]))
        self.assertIsNone(form_cost_per_pupil.parse(self.ROWS[:1]))


class SchoolFundingTests(unittest.TestCase):
    def test_conways_form(self):
        with Session(engine) as session:
            [conway] = school_funding_service.get_district_form_costs(session, district_id=CONWAY, year=2026)
        self.assertEqual((conway.total, conway.adm_total), (28329.77, 1319.31))

    def test_the_state_is_school_districts_and_says_whose_forms_are_missing(self):
        with Session(engine) as session:
            [state] = school_funding_service.get_state_form_costs(session, year=2026)
            charters = session.execute(text("""
                SELECT COUNT(*) FROM form_cost_per_pupil c JOIN doe_form f ON f.id = c.doe_form_id_fk
                JOIN district d ON d.id = f.district_id_fk WHERE f.year = 2026 AND d.kind = 'charter'
            """)).scalar()
            every = session.execute(text("""
                SELECT COUNT(*) FROM form_cost_per_pupil c JOIN doe_form f ON f.id = c.doe_form_id_fk WHERE f.year = 2026
            """)).scalar()
        self.assertEqual(state.districts, every - charters)
        self.assertGreater(charters, 0)
        self.assertTrue(20000 < state.total < 28000)
        self.assertIn("Unity", state.districts_missing)

    def test_revenue_is_one_of_three_sources(self):
        with Session(engine) as session:
            rows = school_funding_service.get_district_revenue_sources(session, district_id=CONWAY)
            states = school_funding_service.get_state_revenue_sources(session)
        for row in [*rows, *states]:
            self.assertAlmostEqual(row.property_tax + row.state_federal + row.other, row.total, places=1)
            self.assertLessEqual(row.swept, row.property_tax)
            self.assertLessEqual(row.building_aid, row.state_federal)
            self.assertLessEqual(row.tuition_from_districts, row.tuition)
            self.assertLessEqual(row.tuition + row.meal_sales + row.interest + row.gifts, row.other + 0.01)
        by_year = {r.year: r for r in rows}
        self.assertEqual(by_year[2026].property_tax, 23735207 + 3567733)
        self.assertEqual((by_year[2016].building_aid, by_year[2026].building_aid), (1060664.1, 0))

    def test_tuition_from_districts_is_told_from_families(self):
        # Milan's is Dummer's, for its younger students; New Castle's is from families
        with Session(engine) as session:
            milan, new_castle = (school_funding_service.get_district_revenue_sources(session, district_id=session.execute(
                text("SELECT id FROM district WHERE name = :name"), {"name": name}).scalar(), year=2026)[0] for name in ("Milan", "New Castle"))
        self.assertEqual((milan.tuition, milan.tuition_from_districts), (271125.82, 271125.82))
        self.assertGreater(new_castle.tuition, 100000)
        self.assertEqual(new_castle.tuition_from_districts, 0)

    def test_the_states_shares_are_nheds_for_2025(self):
        with Session(engine) as session:
            [state] = school_funding_service.get_state_revenue_sources(session, year=2025)
        shares = [round(100 * value / state.total, 1) for value in (state.property_tax, state.state_federal, state.other)]
        self.assertEqual(shares, [69.8, 24.6, 5.7])


if __name__ == "__main__":
    unittest.main()
