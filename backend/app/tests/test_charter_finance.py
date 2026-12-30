"""Charter schools' DOE-25 forms, and what the statewide finance totals leave out. Reads the database."""
import unittest

from sqlalchemy import text
from sqlmodel import Session

from app.core.db import engine
from app.etl import finance, location

CLAREMONT = 101
WAITING_YEAR = 2026
TOTALS = {"revenue": "revenue_state_total", "expenditure": "expenditure_state_total"}


class CharterFinanceTest(unittest.TestCase):
    def setUp(self):
        self.session = Session(engine)
        self.conn = self.session.connection()

    def tearDown(self):
        self.session.rollback()
        self.session.close()

    def total(self, table: str, year: int) -> float:
        return float(self.conn.execute(text(f"SELECT COALESCE(SUM(value), 0) FROM {table} WHERE year = :year"), {"year": year}).scalar())

    def reported(self, name: str, year: int, kind: str) -> float:
        return float(self.conn.execute(text(f"""
            SELECT COALESCE(SUM(v.value), 0) FROM {name} v JOIN doe_form f ON f.id = v.doe_form_id_fk
            JOIN district d ON d.id = f.district_id_fk WHERE f.year = :year AND d.kind = :kind
        """), {"year": year, "kind": kind}).scalar())

    def file_claremont(self):
        """A form for Claremont in the waiting year, undone with the test's transaction"""
        self.conn.execute(text("INSERT INTO doe_form (district_id_fk, year) VALUES (:id, :year) ON CONFLICT DO NOTHING"),
                          {"id": CLAREMONT, "year": WAITING_YEAR})

    def test_charter_schools_have_forms_from_2013(self):
        forms = dict(self.conn.execute(text("""
            SELECT f.year, COUNT(*) FROM doe_form f JOIN district d ON d.id = f.district_id_fk
            WHERE d.kind = 'charter' GROUP BY f.year
        """)).all())
        self.assertEqual(sorted(forms), list(range(2013, max(forms) + 1)))
        self.assertEqual((forms[2013], forms[2025]), (17, 32))

    def test_closed_charter_schools_are_marked_as_charters(self):
        """Cocheco (707), which closed in 2022: added before district.kind existed, it was marked as a district"""
        kind = text("SELECT kind FROM district WHERE id = 707")
        self.assertEqual(self.conn.execute(kind).scalar(), "charter")
        self.conn.execute(text("UPDATE district SET kind = 'district' WHERE id = 707"))
        self.assertEqual(location.set_former_kinds(self.conn), 1)
        self.assertEqual(self.conn.execute(kind).scalar(), "charter")

    def test_statewide_totals_are_school_districts_only(self):
        for name, table in TOTALS.items():
            with self.subTest(table=table):
                self.assertGreater(self.reported(name, 2025, "charter"), 0)
                self.assertAlmostEqual(self.total(table, 2025), self.reported(name, 2025, "district"), places=0)

    def test_a_year_has_no_statewide_totals_until_the_district_it_waits_for_files(self):
        self.conn.execute(text("DELETE FROM doe_form WHERE district_id_fk = :id AND year = :year"), {"id": CLAREMONT, "year": WAITING_YEAR})
        self.assertEqual(finance.years_waiting(self.conn, [2025, WAITING_YEAR]), {WAITING_YEAR: [CLAREMONT]})
        finance.rebuild_state_totals(self.conn, [2025, WAITING_YEAR])
        for table in TOTALS.values():
            self.assertEqual(self.total(table, WAITING_YEAR), 0)
            self.assertGreater(self.total(table, 2025), 0)

        self.file_claremont()
        self.assertEqual(finance.years_waiting(self.conn, [WAITING_YEAR]), {})
        finance.rebuild_state_totals(self.conn, [WAITING_YEAR])
        for name, table in TOTALS.items():
            self.assertAlmostEqual(self.total(table, WAITING_YEAR), self.reported(name, WAITING_YEAR, "district"), places=0)

    def test_statewide_students_cover_the_same_districts_and_years(self):
        years = {name: {year for (year,) in self.conn.execute(text(f"SELECT DISTINCT year FROM {table}"))}
                 for name, table in {**TOTALS, "students": "doe_form_adm_state"}.items()}
        self.assertEqual(years["students"], years["revenue"])
        self.assertEqual(years["students"], years["expenditure"])
        students, districts = self.conn.execute(text("""
            SELECT (SELECT total FROM doe_form_adm_state WHERE year = 2025),
                   (SELECT SUM(a.total) FROM doe_form_adm a JOIN doe_form f ON f.id = a.doe_form_id_fk
                    JOIN district d ON d.id = f.district_id_fk WHERE f.year = 2025 AND d.kind = 'district')
        """)).one()
        self.assertEqual(students, districts)


if __name__ == "__main__":
    unittest.main()
