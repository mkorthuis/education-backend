"""
Tests for the notes about districts' spending, run against the local database after `alembic upgrade head`:

    docker exec -w /app education-backend-backend-1 python -m unittest app.tests.test_spending_notes -v
"""
import csv
import os
import tempfile
import unittest

from sqlalchemy import text
from sqlmodel import Session

from app.core.db import engine
from app.etl import spending_notes
from app.etl.core import load_config
from app.service.public.school_funding_service import school_funding_service

CONFIG = load_config(spending_notes.CONFIG)
CONWAY, JACKSON = 113, 271
HEADER = ["district_id", "district", "kind", "year", "text", "source", "checked"]


class SpendingNoteFileTests(unittest.TestCase):
    def setUp(self):
        with engine.connect() as conn:
            self.districts = {i: name for i, name in conn.execute(text("SELECT id, name FROM district"))}

    def read(self, *rows):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "notes.csv")
            with open(path, "w", newline="") as f:
                csv.writer(f).writerows([HEADER, *rows])
            return spending_notes.read({"file": path}, self.districts)

    def test_the_file_checks_out(self):
        self.assertGreater(len(spending_notes.read(CONFIG, self.districts)), 10)

    def test_a_row_that_doesnt_check_stops_the_load(self):
        good = [CONWAY, "Conway", "note", 2026, "Buildings is higher than usual.", "Minutes", "2026-12-31"]
        self.assertEqual(len(self.read(good)), 1)
        for column, value, message in ((1, "Jackson", "district 113 is 'Conway'"), (2, "remark", "kind must be"), (4, "No period", "ends with a period"),
                                       (5, " ", "no source")):
            with self.assertRaisesRegex(ValueError, message):
                self.read([value if i == column else cell for i, cell in enumerate(good)])
        with self.assertRaisesRegex(ValueError, "more than once"):
            self.read(good, good)
        # Where tuition goes: one a year, and not a sentence of its own
        goes = [JACKSON, "Jackson", "tuition", 2026, "Kennett High", "Contract", "2026-12-31"]
        with self.assertRaisesRegex(ValueError, "more than once"):
            self.read(goes, [*goes[:4], "Another school", *goes[5:]])


class SpendingNoteLoadTests(unittest.TestCase):
    def test_a_districts_notes(self):
        with Session(engine) as session:
            conway = school_funding_service.get_spending_notes(session, district_id=CONWAY)
            jackson = school_funding_service.get_spending_notes(session, district_id=JACKSON, year=2026)
            every = school_funding_service.get_spending_notes(session)
        self.assertIn(("note", 2026, "Buildings is higher than usual because of about $1.3M in repairs paid from savings."), [(n.kind, n.year, n.text) for n in conway])
        self.assertEqual([(n.kind, n.text) for n in jackson], [("tuition", "Bartlett's school (grades 7 and 8) and Kennett High")])
        self.assertTrue(all(n.source for n in every))
        with engine.connect() as conn:
            districts = {i: name for i, name in conn.execute(text("SELECT id, name FROM district"))}
        self.assertEqual(len(every), len(spending_notes.read(CONFIG, districts)))


if __name__ == "__main__":
    unittest.main()
