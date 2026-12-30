"""Charter schools' DOE-25 forms, FY2013 to FY2026

Loads the annual financial reports of public charter schools' boards (district.kind = 'charter'), which
had never been saved: 320 forms for FY2013-FY2025 from NHED's DOE-25 Reports page and 38 for FY2026, not
listed there yet, all saved on 2026-12-30 as assets/finance/YYYY/{school}-doe-25-YYYY.xlsx.

Statewide totals stay school districts' only, as they have always been: charter schools' forms are left out
of revenue_state_total and expenditure_state_total (app/etl/finance.py) and, here, of doe_form_adm_state,
which also keeps to the years those totals have. FY2026 has none until Claremont's form is loaded.

Closed charter schools' boards are marked as charters first: in a database whose migrations added them
before district.kind existed, production's among them, they were marked as school districts.

Revision ID: 9e6b3d5c1a48
Revises: 8c4a1f7d2b96
Create Date: 2026-12-30 20:30:00.000000

"""
from alembic import op
from sqlalchemy import text
import logging

from app.etl import finance, location
from app.etl.core import refresh_dependent_views

logger = logging.getLogger('alembic.runtime.migration')

# revision identifiers, used by Alembic.
revision = '9e6b3d5c1a48'
down_revision = '8c4a1f7d2b96'
branch_labels = None
depends_on = None

YEARS = range(2013, 2027)


def create_adm_state_view(source: str):
    """doe_form_adm_state (first built by bfd3c152c0c9): average daily membership by year, over the given forms"""
    op.execute("DROP MATERIALIZED VIEW IF EXISTS doe_form_adm_state")
    op.execute(f"""
        CREATE MATERIALIZED VIEW doe_form_adm_state AS
        SELECT df.year AS year, SUM(dfa.elementary) AS elementary, SUM(dfa.middle) AS middle,
               SUM(dfa.high) AS high, SUM(dfa.total) AS total
        FROM doe_form_adm dfa
        JOIN doe_form df ON dfa.doe_form_id_fk = df.id
        {source}
        GROUP BY df.year
    """)
    # Unique, so the ETL can refresh the view CONCURRENTLY (without blocking reads)
    op.execute("CREATE UNIQUE INDEX idx_doe_form_adm_state_year ON doe_form_adm_state (year)")


def upgrade():
    location.set_former_kinds(op.get_bind())
    create_adm_state_view("""
        JOIN district d ON d.id = df.district_id_fk
        WHERE d.kind <> 'charter' AND EXISTS (SELECT 1 FROM revenue_state_total t WHERE t.year = df.year)
    """)
    counts = finance.load(op.get_bind(), years=YEARS, kind='charter')
    logger.info(f"Loaded charter schools' DOE-25 forms: {counts}")


def downgrade():
    # The forms' balance sheet, revenue, expenditure and ADM rows are deleted with them (ON DELETE CASCADE)
    conn = op.get_bind()
    conn.execute(text("DELETE FROM doe_form f USING district d WHERE d.id = f.district_id_fk AND d.kind = 'charter'"))
    finance.rebuild_state_totals(conn, list(YEARS))
    create_adm_state_view("")
    for table in (finance.FORM_TABLE, *finance.VALUE_TABLES.values()):
        refresh_dependent_views(conn, table)
