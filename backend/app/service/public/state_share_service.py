import logging
from collections import defaultdict
from typing import Optional

from fastapi import HTTPException
from sqlalchemy import text
from sqlmodel import Session

from app.etl.core import load_config
from app.schema.state_share_schema import StateShareModelGet
from app.service.public.census_finance_service import census_finance_service

logger = logging.getLogger(__name__)

# The SWEPT for a tax year is levied on the equalized values of two years before (tax year 2025's on April 1,
# 2023's), not counting utility property; the test checks every town's rate is the same on that base
SWEPT_BASE_LAG = 2

# Census's household income brackets (B19001), lowest first, as the views name them
INCOME_BRACKETS = ("hh_income_under_10k", "hh_income_10k_15k", "hh_income_15k_20k", "hh_income_20k_25k", "hh_income_25k_30k",
                   "hh_income_30k_35k", "hh_income_35k_40k", "hh_income_40k_45k", "hh_income_45k_50k", "hh_income_50k_60k",
                   "hh_income_60k_75k", "hh_income_75k_100k", "hh_income_100k_125k", "hh_income_125k_150k",
                   "hh_income_150k_200k", "hh_income_200k_plus")

# DOE-25 revenue accounts, sorted the way the Census Bureau counts school revenue: SWEPT and the adequacy
# grant are state money; tuition and services between NH districts, borrowing and transfers aren't revenue
ADEQUACY_GRANT, SWEPT = "3111", "3112"
PANDEMIC_RELIEF = "4595"  # ESSER, which ended in 2024-25
BETWEEN_DISTRICTS = ("1321", "1322", "1323", "1951", "1952", "1953")


def _number(value) -> Optional[float]:
    return None if value is None else float(value)


def _whole_towns() -> dict:
    """Each part the DOE reports apart from its town, and that town: property_tax_config's combined_towns
    (Penacook's 429 is in Concord's 111)"""
    combined = load_config("property_tax_config.yaml").get("combined_towns") or {}
    return {part: int(town) for town, parts in combined.items() for part in parts if part != int(town)}


class StateShareService:
    def _year(self, session: Session) -> int:
        """The latest tax year with every publisher's figures: the DOE's valuations, DRA's rates for nearly every
        town, and the adequacy aid for the fiscal year it pays for"""
        year = session.execute(text("""
            SELECT MAX(s.tax_year) FROM (SELECT tax_year FROM town_school_tax GROUP BY tax_year) s
            WHERE (SELECT COUNT(*) FROM town_property_tax p WHERE p.tax_year = s.tax_year) >= 230
              AND EXISTS (SELECT 1 FROM state_adequacy_aid a WHERE a.fiscal_year = s.tax_year + 1)
        """)).scalar()
        if year is None:
            raise HTTPException(status_code=404, detail="No tax year has the figures the model needs")
        return year

    def _doe25(self, session: Session) -> tuple:
        """The latest year of districts' financial reports, and its revenue by the model's parts"""
        year = session.execute(text("SELECT MAX(year) FROM revenue_state_total")).scalar()
        parts = defaultdict(float)
        for row in session.execute(text("""
                SELECT t.account_no, SUM(r.value) AS value FROM revenue_state_total r
                JOIN revenue_entry_type t ON t.id = r.revenue_entry_type_id_fk
                WHERE r.year = :year GROUP BY t.account_no
            """), {"year": year}).mappings():
            account, value = row["account_no"], float(row["value"] or 0)
            if account in (ADEQUACY_GRANT, SWEPT):
                continue  # the model takes these from the adequacy aid calculation
            if account.startswith("3"):
                parts["other_state_aid"] += value
            elif account == PANDEMIC_RELIEF:
                parts["federal_relief"] += value
            elif account.startswith("4"):
                parts["federal"] += value
            elif account.startswith("1") and not account.startswith("11") and account not in BETWEEN_DISTRICTS:
                parts["local_other"] += value
        return year, parts

    def _towns(self, session: Session, tax_year: int) -> list:
        params = {"tax_year": tax_year, "fiscal_year": tax_year + 1, "base_year": tax_year - SWEPT_BASE_LAG}
        aid = defaultdict(dict)
        for row in session.execute(text("""
                SELECT a.town_id_fk, c.code, a.value FROM town_adequacy_aid a
                JOIN adequacy_aid_component c ON c.id = a.component_id_fk
                WHERE a.fiscal_year = :fiscal_year AND c.code IN (
                    'resident_adm_base', 'total_cost_adequate_education', 'extraordinary_need_grant',
                    'fiscal_capacity_disparity_aid', 'hold_harmless_grant', 'hold_harmless_95pct_grant', 'swept',
                    'adequacy_grant', 'final_total_state_grant')
            """), params).mappings():
            aid[row["town_id_fk"]][row["code"]] = float(row["value"])
        districts = defaultdict(list)
        for row in session.execute(text("""
                SELECT x.town_id_fk, d.name FROM town_district_xref x JOIN district d ON d.id = x.district_id_fk
                WHERE d.name <> 'In-State Facility' ORDER BY d.name
            """)).mappings():
            districts[row["town_id_fk"]].append(row["name"])
        acs_release = session.execute(text("SELECT MAX(release_year) FROM town_acs_summary")).scalar()
        brackets = {row["town_id_fk"]: [float(row[k] or 0) for k in INCOME_BRACKETS] for row in session.execute(text(f"""
            SELECT town_id_fk, {", ".join(INCOME_BRACKETS)} FROM town_acs_income WHERE release_year = :release
        """), {"release": acs_release}).mappings()}
        rows = session.execute(text("""
            SELECT t.id, t.name, s.local_education_tax, s.state_education_tax, s.assessed_valuation,
                   s.assessed_valuation_with_utilities, s.equalized_valuation, s.equalized_valuation_with_utilities,
                   b.equalized_valuation AS swept_base,
                   p.municipal_rate, p.county_rate, p.local_education_rate, p.state_education_rate, p.total_rate,
                   p.equalization_ratio,
                   a.population, a.households, a.per_capita_income, a.median_household_income, a.median_home_value,
                   a.owner_occupied_pct, a.seasonal_pct, a.median_gross_rent
            FROM town_school_tax s
            JOIN town t ON t.id = s.town_id_fk
            JOIN town_school_tax b ON b.town_id_fk = s.town_id_fk AND b.tax_year = :base_year
            LEFT JOIN town_property_tax p ON p.town_id_fk = s.town_id_fk AND p.tax_year = s.tax_year
            LEFT JOIN town_acs_summary a ON a.town_id_fk = s.town_id_fk AND a.release_year = :acs_release
            WHERE s.tax_year = :tax_year ORDER BY t.name
        """), {**params, "acs_release": acs_release}).mappings().all()
        towns = []
        for r in rows:
            parts = aid.get(r["id"], {})
            cost = parts.get("total_cost_adequate_education")
            formula = None if cost is None else (
                cost + parts.get("extraordinary_need_grant", 0) + parts.get("fiscal_capacity_disparity_aid", 0))
            hold_harmless = None if not parts else parts.get("hold_harmless_grant", 0) + parts.get("hold_harmless_95pct_grant", 0)
            towns.append({
                "town_id": r["id"], "name": r["name"], "districts": districts.get(r["id"], []),
                "resident_students": parts.get("resident_adm_base"), "cost_adequate_education": cost,
                "formula_aid": formula, "hold_harmless": hold_harmless,
                # The valuations report's state education tax is the next fiscal year's SWEPT
                "swept": float(r["state_education_tax"]),
                "adequacy_grant": parts.get("adequacy_grant"), "final_total_state_grant": parts.get("final_total_state_grant"),
                "swept_base": float(r["swept_base"]), "local_education_tax": float(r["local_education_tax"]),
                **{k: float(r[k]) for k in ("assessed_valuation", "assessed_valuation_with_utilities",
                                            "equalized_valuation", "equalized_valuation_with_utilities")},
                **{k: _number(r[k]) for k in ("municipal_rate", "county_rate", "local_education_rate",
                                              "state_education_rate", "total_rate", "equalization_ratio", "population",
                                              "households", "per_capita_income", "median_household_income",
                                              "median_home_value", "owner_occupied_pct", "seasonal_pct",
                                              "median_gross_rent")},
                "income_brackets": brackets.get(r["id"]),
                "acs_release": f"{acs_release - 4}-{acs_release}" if acs_release and r["households"] is not None else None,
            })
        names, wholes = {town["town_id"]: town["name"] for town in towns}, _whole_towns()
        for town in towns:
            town["part_of"] = names.get(wholes.get(town["town_id"]))
        return towns

    def _revenue_sources(self, session: Session) -> list:
        """Each General Fund and Education Trust Fund source in the latest audited fiscal year, but SWEPT: the model
        takes it town by town from the DOE"""
        return [dict(r) for r in session.execute(text("""
            SELECT s.code, s.name, r.fiscal_year, r.status, r.general_fund, r.education_trust_fund, r.total,
                   r.rate_base_total, s.kind, s.rate, s.rate_unit, s.rate_text, s.base_text, s.citation,
                   s.state_share_of_increase, s.source_url, r.source_url AS revenue_source_url, s.note
            FROM state_revenue r JOIN state_revenue_source s ON s.id = r.state_revenue_source_id_fk
            WHERE r.fiscal_year = (SELECT MAX(fiscal_year) FROM state_revenue WHERE status = 'actual')
              AND s.code <> 'swept'
            ORDER BY s.display_order
        """)).mappings().all()]

    def _national(self, session: Session) -> list:
        """Every state's shares in the Census's latest year, the only one the page compares"""
        latest = session.execute(text("SELECT MAX(year) FROM census_state_revenue")).scalar()
        return [{
            "year": row["year"], "code": row["jurisdiction"]["code"], "name": row["jurisdiction"]["name"],
            "kind": row["jurisdiction"]["kind"], "state_share": row["state"]["share_of_total"],
            "federal_share": row["federal"]["share_of_total"], "local_share": row["local"]["share_of_total"],
        } for row in census_finance_service.get_summary(session, year=latest) if row["total"]["amount"]]

    def get_model(self, session: Session) -> StateShareModelGet:
        """Everything the state share page's model starts from"""
        try:
            tax_year = self._year(session)
            towns = self._towns(session, tax_year)
            doe25_year, doe25 = self._doe25(session)
            swept = sum(t["swept"] for t in towns)
            swept_base = sum(t["swept_base"] for t in towns)
            grant = sum(t["adequacy_grant"] or 0 for t in towns)
            local_tax = sum(t["local_education_tax"] for t in towns)
            total = swept + grant + doe25["other_state_aid"] + doe25["federal"] + local_tax + doe25["local_other"]
            acs = session.execute(text(
                "SELECT release_year, median_gross_rent FROM state_acs_summary ORDER BY release_year DESC LIMIT 1"
            )).mappings().first()
            baseline = {
                "fiscal_year": tax_year + 1, "school_year": f"{tax_year}-{str(tax_year + 1)[-2:]}", "tax_year": tax_year,
                "swept": swept, "swept_rate": round(1000 * swept / swept_base, 4),
                "swept_base_tax_year": tax_year - SWEPT_BASE_LAG, "swept_base": swept_base,
                "adequacy_grant": grant,
                "other_state_aid": doe25["other_state_aid"], "other_state_aid_year": doe25_year,
                "federal": doe25["federal"], "federal_year": doe25_year, "federal_relief_left_out": doe25["federal_relief"],
                "local_education_tax": local_tax, "local_other": doe25["local_other"], "local_other_year": doe25_year,
                "total": total, "state_share": round(100 * (swept + grant + doe25["other_state_aid"]) / total, 2),
                "median_gross_rent": _number(acs["median_gross_rent"]) if acs else None,
                "acs_release": f"{acs['release_year'] - 4}-{acs['release_year']}" if acs else None,
            }
            return StateShareModelGet(baseline=baseline, national=self._national(session), towns=towns,
                                      revenue_sources=self._revenue_sources(session))
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Error building the state share model: {e}")
            raise HTTPException(status_code=500, detail="Failed to build the state share model")


state_share_service = StateShareService()
