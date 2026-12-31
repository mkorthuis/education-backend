import logging
from typing import List, Optional

from fastapi import HTTPException
from sqlalchemy import text
from sqlmodel import Session

from app.schema.finance_schema import (
    DistrictRevenueSourcesGet, FormCostPerPupilGet, StateFormCostPerPupilGet, StateRevenueSourcesGet,
    SpendingNoteGet, StateTuitionPaidGet, TuitionPaidGet
)

logger = logging.getLogger(__name__)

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
# Tuition paid by program, and to other states' districts
TUITION = """
    COALESCE(SUM(t.amount) FILTER (WHERE t.program = 'regular'), 0) AS regular,
    COALESCE(SUM(t.amount) FILTER (WHERE t.program = 'special'), 0) AS special,
    COALESCE(SUM(t.amount) FILTER (WHERE t.program = 'vocational'), 0) AS vocational,
    COALESCE(SUM(t.amount) FILTER (WHERE t.paid_to = 'out_of_state_district'), 0) AS out_of_state,
    COALESCE(SUM(t.amount), 0) AS total
"""
REVENUE = """
    FROM doe_form f JOIN district d ON d.id = f.district_id_fk
    JOIN revenue v ON v.doe_form_id_fk = f.id
    JOIN revenue_entry_type t ON t.id = v.revenue_entry_type_id_fk
    WHERE t.account_no !~ '^5'
"""


class SchoolFundingService:
    """Where school districts' money comes from, and what each student costs, from their DOE-25 forms"""

    def get_district_revenue_sources(self, session: Session, *, district_id: int, year: Optional[int] = None) -> List[DistrictRevenueSourcesGet]:
        """A district's revenue by source, for each year it has a form or one of them, oldest first"""
        try:
            return [DistrictRevenueSourcesGet(**r) for r in session.execute(text(f"""
                SELECT f.district_id_fk AS district_id, f.year, {SOURCES} {REVENUE}
                AND f.district_id_fk = :district_id AND (CAST(:year AS INTEGER) IS NULL OR f.year = :year)
                GROUP BY f.district_id_fk, f.year ORDER BY f.year
            """), {"district_id": district_id, "year": year}).mappings().all()]
        except Exception as e:
            logger.error(f"Error fetching a district's revenue sources: {e}")
            raise HTTPException(status_code=500, detail="Failed to fetch the district's revenue sources")

    def get_district_tuition_paid(self, session: Session, *, district_id: int, year: Optional[int] = None) -> List[TuitionPaidGet]:
        """The tuition a district pays, for each year on file or one of them, oldest first; zeros where it pays none"""
        try:
            return [TuitionPaidGet(**r) for r in session.execute(text(f"""
                SELECT f.district_id_fk AS district_id, f.year, {TUITION}
                FROM doe_form f LEFT JOIN form_tuition_paid t ON t.doe_form_id_fk = f.id
                WHERE f.district_id_fk = :district_id AND (CAST(:year AS INTEGER) IS NULL OR f.year = :year)
                  AND f.year IN (SELECT DISTINCT g.year FROM form_tuition_paid p JOIN doe_form g ON g.id = p.doe_form_id_fk)
                GROUP BY f.district_id_fk, f.year ORDER BY f.year
            """), {"district_id": district_id, "year": year}).mappings().all()]
        except Exception as e:
            logger.error(f"Error fetching a district's tuition paid: {e}")
            raise HTTPException(status_code=500, detail="Failed to fetch the district's tuition paid")

    def get_state_tuition_paid(self, session: Session, *, year: Optional[int] = None) -> List[StateTuitionPaidGet]:
        """The tuition all districts pay, for each year on file or one of them, oldest first"""
        try:
            return [StateTuitionPaidGet(**r) for r in session.execute(text(f"""
                SELECT f.year, {TUITION}
                FROM form_tuition_paid t JOIN doe_form f ON f.id = t.doe_form_id_fk
                WHERE CAST(:year AS INTEGER) IS NULL OR f.year = :year
                GROUP BY f.year ORDER BY f.year
            """), {"year": year}).mappings().all()]
        except Exception as e:
            logger.error(f"Error fetching the state's tuition paid: {e}")
            raise HTTPException(status_code=500, detail="Failed to fetch the state's tuition paid")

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
        except Exception as e:
            logger.error(f"Error fetching spending notes: {e}")
            raise HTTPException(status_code=500, detail="Failed to fetch spending notes")

    def get_state_revenue_sources(self, session: Session, *, year: Optional[int] = None) -> List[StateRevenueSourcesGet]:
        """All school districts' revenue by source each year, of the forms that are in, and the districts whose aren't"""
        try:
            rows = session.execute(text(f"""
                SELECT f.year, {SOURCES}, COUNT(DISTINCT f.district_id_fk) AS districts {REVENUE}
                AND d.kind <> 'charter' AND (CAST(:year AS INTEGER) IS NULL OR f.year = :year)
                GROUP BY f.year ORDER BY f.year
            """), {"year": year}).mappings().all()
            missing = {}
            for row in session.execute(text("""
                    SELECT f.year + 1 AS year, d.name FROM doe_form f JOIN district d ON d.id = f.district_id_fk
                    WHERE d.kind <> 'charter' AND NOT EXISTS (
                        SELECT 1 FROM doe_form n WHERE n.district_id_fk = f.district_id_fk AND n.year = f.year + 1)
                    ORDER BY d.name
                """)).mappings():
                missing.setdefault(row["year"], []).append(row["name"])
            return [StateRevenueSourcesGet(**r, districts_missing=missing.get(r["year"], [])) for r in rows]
        except Exception as e:
            logger.error(f"Error fetching the state's revenue sources: {e}")
            raise HTTPException(status_code=500, detail="Failed to fetch the state's revenue sources")

    def get_district_form_costs(self, session: Session, *, district_id: Optional[int] = None, year: Optional[int] = None) -> List[FormCostPerPupilGet]:
        """Each district's cost per pupil from its own form"""
        try:
            return [FormCostPerPupilGet(**r) for r in session.execute(text("""
                SELECT f.district_id_fk AS district_id, f.year, c.elementary, c.middle, c.high, c.total, c.adm_total
                FROM form_cost_per_pupil c JOIN doe_form f ON f.id = c.doe_form_id_fk
                WHERE (CAST(:district_id AS INTEGER) IS NULL OR f.district_id_fk = :district_id)
                  AND (CAST(:year AS INTEGER) IS NULL OR f.year = :year)
                ORDER BY f.year, f.district_id_fk
            """), {"district_id": district_id, "year": year}).mappings().all()]
        except Exception as e:
            logger.error(f"Error fetching forms' cost per pupil: {e}")
            raise HTTPException(status_code=500, detail="Failed to fetch forms' cost per pupil")

    def get_state_form_costs(self, session: Session, *, year: Optional[int] = None) -> List[StateFormCostPerPupilGet]:
        """All school districts' cost per pupil together, each counted by its average daily membership. For 2024-25 the
        same sum comes within 0.3% of the state's own average."""
        levels = ", ".join(f"SUM(c.{level} * c.adm_{level}) / NULLIF(SUM(c.adm_{level}) FILTER (WHERE c.{level} IS NOT NULL), 0) AS {level}"
                           for level in ("elementary", "middle", "high", "total"))
        try:
            rows = session.execute(text(f"""
                SELECT f.year, {levels}, COUNT(*) AS districts
                FROM form_cost_per_pupil c JOIN doe_form f ON f.id = c.doe_form_id_fk JOIN district d ON d.id = f.district_id_fk
                WHERE d.kind <> 'charter' AND (CAST(:year AS INTEGER) IS NULL OR f.year = :year)
                GROUP BY f.year ORDER BY f.year
            """), {"year": year}).mappings().all()
            missing = {}
            for row in session.execute(text("""
                    SELECT y.year, d.name FROM (SELECT DISTINCT f.year FROM form_cost_per_pupil c JOIN doe_form f ON f.id = c.doe_form_id_fk) y
                    JOIN district_cost_per_pupil p ON p.year = y.year - 1 AND p.total IS NOT NULL
                    JOIN district d ON d.id = p.district_id_fk AND d.kind <> 'charter'
                    WHERE NOT EXISTS (SELECT 1 FROM form_cost_per_pupil c JOIN doe_form f ON f.id = c.doe_form_id_fk
                                      WHERE f.year = y.year AND f.district_id_fk = d.id)
                    ORDER BY d.name
                """)).mappings():
                missing.setdefault(row["year"], []).append(row["name"])
            return [StateFormCostPerPupilGet(**r, districts_missing=missing.get(r["year"], [])) for r in rows]
        except Exception as e:
            logger.error(f"Error fetching the state's cost per pupil from forms: {e}")
            raise HTTPException(status_code=500, detail="Failed to fetch the state's cost per pupil from forms")


school_funding_service = SchoolFundingService()
