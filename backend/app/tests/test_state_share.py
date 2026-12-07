"""
Tests for the state revenue load and the state share model's API, run against the local database after
`alembic upgrade head`:

    docker exec -w /app education-backend-backend-1 python -m unittest app.tests.test_state_share -v
"""
import copy
import unittest

import pandas as pd
from sqlmodel import Session

from app.core.db import engine
from app.etl import state_revenue
from app.etl.core import load_config
from app.service.public.state_share_service import state_share_service

CONFIG = load_config(state_revenue.CONFIG)


class StateRevenueParseTests(unittest.TestCase):
    def setUp(self):
        self.sources, self.revenue = state_revenue.read(CONFIG)

    def test_every_year_adds_up_to_the_report(self):
        for year, report in CONFIG["expected_totals"].items():
            total = sum(r["total"] for r in self.revenue if r["fiscal_year"] == int(year))
            self.assertAlmostEqual(total, report["total"], delta=report.get("tolerance", state_revenue.TOLERANCE))

    def test_a_rate_source_has_its_rate(self):
        for source in self.sources:
            if source["kind"] == "rate":
                self.assertIsNotNone(source["rate"], source["code"])
                self.assertIn(source["rate_unit"], state_revenue.RATE_UNITS)

    def test_a_year_that_doesnt_add_up_stops_the_load(self):
        expected = copy.deepcopy(CONFIG["expected_totals"])
        year = next(iter(expected))
        expected[year]["total"] += 10_000_000
        with self.assertRaisesRegex(ValueError, "add up to"):
            state_revenue.check_totals(self.revenue, expected)

    def test_a_row_whose_funds_dont_add_up_stops_the_load(self):
        df = pd.DataFrame([{"code": self.sources[0]["code"], "fiscal_year": 2025, "status": "actual", "general_fund": 100,
                            "education_trust_fund": 5000, "total": 100, "rate_base_total": None, "source_url": None,
                            "note": None}])
        with self.assertRaisesRegex(ValueError, "don't add up"):
            state_revenue.parse_revenue(df, "test.csv", {self.sources[0]["code"]})

    def test_meals_and_rooms_raises_more_than_the_state_keeps(self):
        meals = next(r for r in self.revenue if r["code"] == "meals_rooms" and r["fiscal_year"] == 2025)
        self.assertEqual((meals["total"], meals["rate_base_total"]), (338_674_000, 481_100_000))
        self.assertEqual(next(s for s in self.sources if s["code"] == "meals_rooms")["state_share_of_increase"], 70)

    def test_an_unknown_source_stops_the_load(self):
        df = pd.DataFrame([{"code": "nope", "fiscal_year": 2025, "status": "actual", "general_fund": None,
                            "education_trust_fund": None, "total": 1, "rate_base_total": None, "source_url": None, "note": None}])
        with self.assertRaisesRegex(ValueError, "isn't in the sources file"):
            state_revenue.parse_revenue(df, "test.csv", {"bpt"})


class StateShareModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with Session(engine) as session:
            cls.model = state_share_service.get_model(session).model_dump()

    def test_the_latest_year_with_every_towns_figures(self):
        baseline = self.model["baseline"]
        self.assertEqual((baseline["tax_year"], baseline["fiscal_year"], baseline["school_year"]), (2025, 2026, "2025-26"))
        self.assertEqual(len(self.model["towns"]), 237)

    def test_swept_is_one_rate_on_the_equalized_values_of_two_years_before(self):
        # Tax year 2025's SWEPT is $1.12 per $1,000 of April 1, 2023 equalized value, in every town
        self.assertEqual(self.model["baseline"]["swept_base_tax_year"], 2023)
        self.assertAlmostEqual(self.model["baseline"]["swept_rate"], 1.12, places=3)
        for town in self.model["towns"]:
            self.assertAlmostEqual(1000 * town["swept"] / town["swept_base"], 1.12, delta=0.001, msg=town["name"])

    def test_the_state_share_counts_swept_as_state_money(self):
        baseline = self.model["baseline"]
        state = baseline["swept"] + baseline["adequacy_grant"] + baseline["other_state_aid"]
        self.assertAlmostEqual(baseline["state_share"], round(100 * state / baseline["total"], 2), places=2)
        self.assertTrue(27 < baseline["state_share"] < 29)
        # The towns' grants are the DOE's state total
        self.assertAlmostEqual(baseline["adequacy_grant"], 716_082_727.56, delta=1)

    def test_every_states_share_by_year(self):
        nh = next(row for row in self.model["national"] if row["code"] == "NH" and row["year"] == 2024)
        self.assertAlmostEqual(nh["state_share"], 28.35, places=2)
        lowest = min((row for row in self.model["national"] if row["year"] == 2024 and row["kind"] == "state" and row["code"] != "DC"),
                     key=lambda row: row["state_share"])
        self.assertEqual(lowest["code"], "NH")

    def test_revenue_sources_leave_swept_to_the_towns(self):
        codes = [source["code"] for source in self.model["revenue_sources"]]
        self.assertNotIn("swept", codes)
        self.assertIn("bpt", codes)
        self.assertEqual({source["fiscal_year"] for source in self.model["revenue_sources"]}, {2025})

    def test_households_by_income(self):
        bedford = next(town for town in self.model["towns"] if town["name"] == "Bedford")
        self.assertEqual(len(bedford["income_brackets"]), 16)
        self.assertAlmostEqual(sum(bedford["income_brackets"]), bedford["households"], delta=1)

    def test_the_states_median_rent_for_towns_without_one(self):
        self.assertEqual(self.model["baseline"]["median_gross_rent"], 1491)
        self.assertEqual(self.model["baseline"]["acs_release"], "2020-2024")
        self.assertIsNone(next(town for town in self.model["towns"] if town["name"] == "Grantham")["median_gross_rent"])

    def test_a_town_without_census_figures(self):
        penacook = next(town for town in self.model["towns"] if town["name"] == "Penacook")
        self.assertIsNone(penacook["households"])
        self.assertIsNone(penacook["acs_release"])

    def test_a_part_of_a_town_names_its_town(self):
        towns = {town["name"]: town for town in self.model["towns"]}
        self.assertEqual(towns["Penacook"]["part_of"], "Concord")
        self.assertIsNone(towns["Concord"]["part_of"])

    def test_the_national_shares_are_the_latest_years(self):
        self.assertEqual({row["year"] for row in self.model["national"]}, {2024})


class StateShareApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from fastapi.testclient import TestClient
        from app.core.config import settings
        from app.main import app
        cls.api, cls.prefix = TestClient(app), f"{settings.API_V1_STR}/finance/state-share"

    def test_the_model(self):
        response = self.api.get(f"{self.prefix}/model")
        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertEqual(set(body), {"baseline", "national", "towns", "revenue_sources"})
        bedford = next(town for town in body["towns"] if town["name"] == "Bedford")
        self.assertEqual(bedford["districts"], ["Bedford"])
        self.assertIsNotNone(bedford["total_rate"])


if __name__ == "__main__":
    unittest.main()
