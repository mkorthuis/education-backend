"""
Tests for the home value load and API, run against the local database after `alembic upgrade head`:

    docker exec -w /app education-backend-backend-1 python -m unittest app.tests.test_home_value -v
"""
import copy
import csv
import datetime
import os
import tempfile
import unittest

from sqlalchemy import text
from sqlmodel import Session

from app.core.db import engine
from app.etl import home_value
from app.etl.core import load_config
from app.service.public.home_value_service import home_value_service

CONFIG = load_config(home_value.CONFIG)
CONWAY, HARTS_LOCATION = 113, "Hart's Location"
APRIL_2025, NEWEST = datetime.date(2025, 4, 30), datetime.date(2026, 11, 30)


class HomeValueFileTests(unittest.TestCase):
    def setUp(self):
        with engine.connect() as conn:
            self.towns = {name: i for i, name in conn.execute(text("SELECT id, name FROM town"))}

    def test_new_hampshires_cities_are_kept_in_whole_dollars(self):
        with tempfile.TemporaryDirectory() as folder:
            source, kept = os.path.join(folder, "all.csv"), os.path.join(folder, "nh", "kept.csv")
            with open(source, "w", newline="") as f:
                csv.writer(f).writerows([
                    ["RegionID", "RegionName", "RegionType", "State", "2026-10-31", "2026-11-30"],
                    [1, "Conway", "city", "NH", "444000.4", "445445.49"], [2, "Conway", "city", "AR", "1", "2"],
                    [3, "Albany", "city", "NH", "", "300000.5"]])
            self.assertEqual(home_value.keep_new_hampshire(source, kept), 2)
            with open(kept) as f:
                self.assertEqual(f.read(), "place,2026-10-31,2026-11-30\nAlbany,,300000\nConway,444000,445445\n")
            with open(source, "w") as f:
                f.write("RegionName,Something\nConway,1\n")
            with self.assertRaisesRegex(ValueError, "file has changed"):
                home_value.keep_new_hampshire(source, kept)

    def test_every_place_is_a_town_or_listed(self):
        rows = home_value.read(CONFIG, self.towns)
        values = {(town, month): value for town, month, value in rows}
        self.assertEqual(len(values), len(rows))
        self.assertEqual(values[(CONWAY, APRIL_2025)], 431416)
        self.assertIn((self.towns[HARTS_LOCATION], NEWEST), values)
        config = copy.deepcopy(CONFIG)
        config["not_towns"] = ["Groveton"]
        with self.assertRaisesRegex(ValueError, "West Chesterfield"):
            home_value.read(config, self.towns)


class HomeValueLoadTests(unittest.TestCase):
    def test_a_town_a_year_or_every_towns_newest(self):
        with Session(engine) as session:
            conway = home_value_service.get_towns(session, town_id=CONWAY)
            self.assertEqual((conway[-1].month, conway[-1].value), (NEWEST, 445445))
            self.assertEqual([v.month for v in conway], sorted(v.month for v in conway))
            self.assertEqual(len(home_value_service.get_towns(session, town_id=CONWAY, year=2025)), 12)
            newest = home_value_service.get_towns(session)
            self.assertEqual(len(newest), len({v.town_id for v in newest}))
            self.assertGreaterEqual(len(newest), 233)
            self.assertEqual([(v.month, v.value) for v in home_value_service.get_state(session)], [(APRIL_2025, 482142), (NEWEST, 501325)])

    def test_loading_again_changes_nothing_and_drops_months_no_longer_in_the_file(self):
        with engine.connect() as conn:
            transaction = conn.begin()
            try:
                conn.execute(text("INSERT INTO town_home_value (town_id_fk, month, value) VALUES (:t, '1999-12-31', 1)"), {"t": CONWAY})
                counts = home_value.load(conn)["town_home_value"]
                self.assertEqual((counts["inserted"], counts["updated"], counts["deleted"]), (0, 0, 1))
                with self.assertRaisesRegex(ValueError, "No home values"):
                    home_value.load(conn, [1990])
            finally:
                transaction.rollback()


if __name__ == "__main__":
    unittest.main()
