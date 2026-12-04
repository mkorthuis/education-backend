"""Goshen's FY2016 DOE-25 form

Goshen's first year as its own district (2015-16, after leaving the Goshen-Lempster Cooperative) had no
DOE-25 form in the finance data. NHED's iPlatform has it (d204203.xlsx, updated 2/23/2024), saved as
assets/finance/2016/goshen-doe-25-2016.xlsx. This loads FY2016 again with it: the other 2016 forms are
unchanged, so only Goshen's rows and the 2016 state totals change. See app/etl/finance.py.

Revision ID: 2e1149bd7c4f
Revises: 13c714f32f84
Create Date: 2026-12-04 16:40:00.000000

"""
from alembic import op
from sqlalchemy import text
import logging

from app.etl import finance
from app.etl.core import refresh_dependent_views

logger = logging.getLogger('alembic.runtime.migration')

# revision identifiers, used by Alembic.
revision = '2e1149bd7c4f'
down_revision = '13c714f32f84'
branch_labels = None
depends_on = None

GOSHEN = 204
YEAR = 2016


def upgrade():
    counts = finance.load(op.get_bind(), years=[YEAR])
    logger.info(f"Loaded FY{YEAR} DOE-25 forms: {counts}")


def downgrade():
    # The form's balance sheet, revenue, expenditure and ADM rows are deleted with it (ON DELETE CASCADE)
    conn = op.get_bind()
    conn.execute(text("DELETE FROM doe_form WHERE district_id_fk = :district AND year = :year"),
                 {"district": GOSHEN, "year": YEAR})
    for table in (finance.FORM_TABLE, finance.ADM_TABLE, *finance.VALUE_TABLES.values()):
        refresh_dependent_views(conn, table)
    finance.rebuild_state_totals(conn, [YEAR])
