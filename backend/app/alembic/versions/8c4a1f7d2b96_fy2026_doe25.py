"""FY2026 (2025-26) DOE-25 forms

Loads the FY2026 annual financial reports of 175 districts, saved from NHED's iPlatform on 2026-12-30 as
assets/finance/2026/{district}-doe-25-2026.xlsx: the districts with earlier forms, and Pasquaney, a new
district (Bridgewater, Groton and Hebron, from Newfound Area) whose first year this is. Claremont's and
Unity's forms weren't available, and FY2026 has no statewide totals until Claremont's is loaded (see
state_totals_wait_for in the config). Charter schools' forms are loaded by the next migration, 9e6b3d5c1a48.

NHED hadn't listed the FY2026 forms on its DOE-25 Reports page yet when they were saved, so they may be
revised. After replacing a workbook, `python -m app.etl load finance --year 2026` loads it again.
See app/etl/finance.py.

Revision ID: 8c4a1f7d2b96
Revises: 5f3b9d2e7a41
Create Date: 2026-12-30 17:45:00.000000

"""
from alembic import op
from sqlalchemy import text
import logging

from app.etl import finance
from app.etl.core import refresh_dependent_views

logger = logging.getLogger('alembic.runtime.migration')

# revision identifiers, used by Alembic.
revision = '8c4a1f7d2b96'
down_revision = '5f3b9d2e7a41'
branch_labels = None
depends_on = None

YEAR = 2026


def upgrade():
    counts = finance.load(op.get_bind(), years=[YEAR])
    logger.info(f"Loaded FY{YEAR} DOE-25 forms: {counts}")


def downgrade():
    # The forms' balance sheet, revenue, expenditure and ADM rows are deleted with them (ON DELETE CASCADE)
    conn = op.get_bind()
    conn.execute(text("DELETE FROM doe_form WHERE year = :year"), {"year": YEAR})
    finance.rebuild_state_totals(conn, [YEAR])
    for table in (finance.FORM_TABLE, finance.ADM_TABLE, *finance.VALUE_TABLES.values()):
        refresh_dependent_views(conn, table)
