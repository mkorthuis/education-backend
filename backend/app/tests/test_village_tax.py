"""
Tests for the village district tax rates, run against the local database after `alembic upgrade head`:

    docker exec -w /app education-backend-backend-1 python -m unittest app.tests.test_village_tax -v
"""
import unittest

from sqlalchemy import text
from sqlmodel import Session

from app.core.db import engine
from app.etl import village_tax
from app.etl.core import load_config
from app.service.public.property_tax_service import property_tax_service

CONFIG = load_config(village_tax.CONFIG)
CONWAY, HAMPTON, CONCORD = 113, 225, 111


class VillageTaxTests(unittest.TestCase):
    def setUp(self):
        with engine.connect() as conn:
            self.towns = {name: i for i, name in conn.execute(text("SELECT id, name FROM town"))}

    def rates(self, town, year):
        with Session(engine) as session:
            return [(v.name, v.rate) for t in property_tax_service.get_towns(session, town_id=town, year=year) for v in t.village_rates]

    def test_every_town_in_the_file_is_the_sites(self):
        rows = village_tax.read(CONFIG, self.towns, [2025, 2026])
        self.assertEqual([sum(r[1] == year for r in rows) for year in (2025, 2026)], [106, 100])
        self.assertEqual(len({r[0] for r in rows if r[1] == 2026}), 65)
        without = {name: i for name, i in self.towns.items() if name != "Conway"}
        with self.assertRaisesRegex(ValueError, "Conway"):
            village_tax.read(CONFIG, without, [2026])

    def test_a_town_has_its_districts_that_raise_a_tax(self):
        self.assertEqual(self.rates(CONWAY, 2026), [("Center Conway Fire", 0.96), ("Fire Assessment", 1.02),
                                                   ("Kearsarge Lighting", 0.28), ("North Conway Water", 1.63)])
        # Its village fire district, dissolved in 2025, is in that year's file at zero
        self.assertEqual([name for name, _ in self.rates(CONWAY, 2025)], ["Center Conway Fire", "Fire Assessment", "Kearsarge Lighting", "North Conway Water"])
        self.assertEqual(self.rates(HAMPTON, 2026), [("Hampton Beach Village", 0.07), ("Hampton Beach Village", 0.5)])
        self.assertEqual(self.rates(CONCORD, 2026), [])

    def test_a_town_without_2026_rates_has_2025s(self):
        chesterfield = self.towns["Chesterfield"]
        self.assertEqual(self.rates(chesterfield, 2025), [("Chesterfield Fire", 0.94), ("Spofford Fire", 1.47)])
        self.assertEqual(self.rates(chesterfield, 2026), [])

    def test_loading_a_year_replaces_only_it(self):
        with engine.connect() as conn:
            transaction = conn.begin()
            try:
                village_tax.load(conn, [2026])
                counts = dict(conn.execute(text("SELECT tax_year, COUNT(*) FROM town_village_tax_rate GROUP BY tax_year")).all())
                self.assertEqual(counts, {2025: 106, 2026: 100})
                with self.assertRaises(ValueError):
                    village_tax.load(conn, [2024])
            finally:
                transaction.rollback()


if __name__ == "__main__":
    unittest.main()
