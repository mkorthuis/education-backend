from collections import defaultdict
from typing import Dict, List, Optional

from sqlalchemy import text
from sqlmodel import Session

from app.schema.finance_schema import (
    DOEFormCostPerPupilGet, ExpenditureTuitionGet, RevenueSourcesGet, SpendingNoteGet, StateCostPerPupilFormsGet,
    StateFinancialReportGet
)
from app.service.dataset_query import fail

# A DOE-25's revenue by who pays it, from its account numbers: 1100s local taxes, 3000s the state, 4000s federal, the
# other 1000s tuition, meals, fees and interest. Of tuition, 1320s and 1330s are from other districts, here and out of
# state; the rest is from families and others. SWEPT is on the state's line 3112, but it's a property tax the town keeps.
# The 5000s are borrowing and transfers between funds, which aren't revenue. For 2024-25 the state's totals come out
# as NHED publishes them: 69.8% property tax, 24.6% state and federal, 5.7% other.
SWEPT, BUILDING_AID = "3112", "3210"
SOURCES = f"""
    COALESCE(SUM(v.value) FILTER (WHERE t.account_no LIKE '11%' OR t.account_no = '{SWEPT}'), 0) AS property_tax,
    COALESCE(SUM(v.value) FILTER (WHERE t.account_no = '{SWEPT}'), 0) AS swept,
    COALESCE(SUM(v.value) FILTER (WHERE t.account_no ~ '^[34]' AND t.account_no <> '{SWEPT}'), 0) AS state_federal,
    COALESCE(SUM(v.value) FILTER (WHERE t.account_no = '{BUILDING_AID}'), 0) AS building_aid,
    COALESCE(SUM(v.value) FILTER (WHERE t.account_no ~ '^1' AND t.account_no NOT LIKE '11%'), 0) AS other,
    COALESCE(SUM(v.value) FILTER (WHERE t.account_no LIKE '13%'), 0) AS tuition,
    COALESCE(SUM(v.value) FILTER (WHERE t.account_no ~ '^13[23]'), 0) AS tuition_from_districts,
    COALESCE(SUM(v.value) FILTER (WHERE t.account_no = '1600'), 0) AS meal_sales,
    COALESCE(SUM(v.value) FILTER (WHERE t.account_no = '1500'), 0) AS interest,
    COALESCE(SUM(v.value) FILTER (WHERE t.account_no = '1920'), 0) AS gifts,
    COALESCE(SUM(v.value), 0) AS total
"""
REVENUE = """
    FROM doe_form f JOIN district d ON d.id = f.district_id_fk
    JOIN revenue v ON v.doe_form_id_fk = f.id
    JOIN revenue_entry_type t ON t.id = v.revenue_entry_type_id_fk
    WHERE t.account_no !~ '^5'
"""


def _names_by_year(session: Session, query: str) -> Dict[int, List[str]]:
    """The names a query of (year, name) gives for each year; none for a year it doesn't have"""
    names = defaultdict(list)
    for year, name in session.execute(text(query)):
        names[year].append(name)
    return names


class SchoolFundingService:
    """Where school districts' money comes from, and what each student costs, from their DOE-25 forms"""

    def report_details(self, session: Session, form_ids: List[int]) -> Dict[int, dict]:
        """What a report gives besides its lines, for each form: its revenue by source, the tuition it paid and its cost per pupil"""
        details: Dict[int, dict] = {form_id: {} for form_id in form_ids}
        forms = {"forms": form_ids}
        for row in session.execute(text(f"SELECT f.id AS form, {SOURCES} {REVENUE} AND f.id = ANY(:forms) GROUP BY f.id"), forms).mappings():
            details[row["form"]]["revenue_sources"] = RevenueSourcesGet(**row)
        # A district that paid none has an empty list; a year whose forms weren't read for it has no list
        for form_id in session.execute(text("""
            SELECT id FROM doe_form WHERE id = ANY(:forms) AND year IN (
                SELECT DISTINCT f.year FROM expenditure_tuition t JOIN doe_form f ON f.id = t.doe_form_id_fk)
        """), forms).scalars():
            details[form_id]["tuition_paid"] = []
        for row in session.execute(text("""
            SELECT doe_form_id_fk AS form, program, paid_to, amount FROM expenditure_tuition WHERE doe_form_id_fk = ANY(:forms)
            ORDER BY program, paid_to
        """), forms).mappings():
            details[row["form"]]["tuition_paid"].append(ExpenditureTuitionGet(**row))
        for row in session.execute(text("""
            SELECT doe_form_id_fk AS form, elementary, middle, high, total, adm_total
            FROM doe_form_cost_per_pupil WHERE doe_form_id_fk = ANY(:forms)
        """), forms).mappings():
            details[row["form"]]["cost_per_pupil"] = DOEFormCostPerPupilGet(**row)
        return details

    def get_spending_notes(self, session: Session, *, district_id: Optional[int] = None, year: Optional[int] = None) -> List[SpendingNoteGet]:
        """The notes about a district's spending, or every district's, by district and year"""
        try:
            return [SpendingNoteGet(**r) for r in session.execute(text("""
                SELECT n.district_id_fk AS district_id, d.name AS district_name, n.kind, n.year, n.text, n.source, n.date_checked
                FROM district_spending_note n JOIN district d ON d.id = n.district_id_fk
                WHERE (CAST(:district_id AS INTEGER) IS NULL OR n.district_id_fk = :district_id)
                  AND (CAST(:year AS INTEGER) IS NULL OR n.year = :year)
                ORDER BY d.name, n.year, n.id
            """), {"district_id": district_id, "year": year}).mappings().all()]
        except Exception:
            raise fail("spending notes")

    def get_state_reports(self, session: Session, *, year: Optional[int] = None) -> List[StateFinancialReportGet]:
        """All school districts' forms together for each year or one of them, oldest first, and the districts whose aren't in"""
        districts = "d.kind <> 'charter' AND (CAST(:year AS INTEGER) IS NULL OR f.year = :year)"
        try:
            revenue = session.execute(text(f"""
                SELECT f.year, {SOURCES}, COUNT(DISTINCT f.district_id_fk) AS districts {REVENUE} AND {districts}
                GROUP BY f.year ORDER BY f.year
            """), {"year": year}).mappings().all()
            tuition = defaultdict(list)
            for row in session.execute(text(f"""
                SELECT f.year, t.program, t.paid_to, SUM(t.amount) AS amount
                FROM expenditure_tuition t JOIN doe_form f ON f.id = t.doe_form_id_fk JOIN district d ON d.id = f.district_id_fk
                WHERE {districts} GROUP BY f.year, t.program, t.paid_to ORDER BY t.program, t.paid_to
            """), {"year": year}).mappings():
                tuition[row["year"]].append(ExpenditureTuitionGet(**row))
            missing = _names_by_year(session, """
                SELECT f.year + 1 AS year, d.name FROM doe_form f JOIN district d ON d.id = f.district_id_fk
                WHERE d.kind <> 'charter' AND NOT EXISTS (
                    SELECT 1 FROM doe_form n WHERE n.district_id_fk = f.district_id_fk AND n.year = f.year + 1)
                ORDER BY d.name
            """)
            costs = self._state_costs(session, districts, year)
            return [StateFinancialReportGet(
                year=r["year"], districts=r["districts"], districts_missing=missing[r["year"]], revenue_sources=RevenueSourcesGet(**r),
                tuition_paid=tuition.get(r["year"]), cost_per_pupil=costs.get(r["year"]),
            ) for r in revenue]
        except Exception:
            raise fail("the state's financial reports")

    def _state_costs(self, session: Session, districts: str, year: Optional[int]) -> Dict[int, StateCostPerPupilFormsGet]:
        """All school districts' cost per pupil together by year, each counted by its average daily membership. For 2024-25 the
        same sum comes within 0.3% of the state's own average."""
        membership = {"elementary": "a.elementary", "middle": "a.middle", "high": "a.high", "total": "c.adm_total"}
        levels = ", ".join(f"SUM(c.{level} * {adm}) / NULLIF(SUM({adm}) FILTER (WHERE c.{level} IS NOT NULL), 0) AS {level}"
                           for level, adm in membership.items())
        rows = session.execute(text(f"""
            SELECT f.year, {levels}, SUM(c.adm_total) AS adm_total, COUNT(*) AS districts
            FROM doe_form_cost_per_pupil c JOIN doe_form f ON f.id = c.doe_form_id_fk JOIN district d ON d.id = f.district_id_fk
            LEFT JOIN doe_form_adm a ON a.doe_form_id_fk = f.id
            WHERE {districts} GROUP BY f.year
        """), {"year": year}).mappings().all()
        missing = _names_by_year(session, """
            SELECT y.year, d.name FROM (SELECT DISTINCT f.year FROM doe_form_cost_per_pupil c JOIN doe_form f ON f.id = c.doe_form_id_fk) y
            JOIN district_cost_per_pupil p ON p.year = y.year - 1 AND p.total IS NOT NULL
            JOIN district d ON d.id = p.district_id_fk AND d.kind <> 'charter'
            WHERE NOT EXISTS (SELECT 1 FROM doe_form_cost_per_pupil c JOIN doe_form f ON f.id = c.doe_form_id_fk
                              WHERE f.year = y.year AND f.district_id_fk = d.id)
            ORDER BY d.name
        """)
        return {r["year"]: StateCostPerPupilFormsGet(**r, districts_missing=missing[r["year"]]) for r in rows}

school_funding_service = SchoolFundingService()
