"""2026 property tax rates

Loads NH DRA's tax year 2026 rates for the 231 towns set by December 28, 2026, from its "Completed Public Tax
Rates" list (assets/property-tax/dra/2026-municipal-tax-rates-2026-12-29.pdf). Six towns weren't set yet:
Chesterfield, Greenville, Lincoln, Northumberland, Richmond and Seabrook. DRA's final file comes in January; after
replacing the rows, `python -m app.etl load property-tax --year 2026` loads them again. NH DOE's school taxes for
2026 come later, so the State Share page and the Ask stay on 2025. See app/etl/property_tax.py.

Revision ID: b7d2f4a90c31
Revises: 9e6b3d5c1a48
Create Date: 2026-12-30 22:30:00.000000

"""
from alembic import op
from sqlalchemy import text
import logging

from app.etl import property_tax
from app.etl.core import refresh_dependent_views

logger = logging.getLogger('alembic.runtime.migration')

# revision identifiers, used by Alembic.
revision = 'b7d2f4a90c31'
down_revision = '9e6b3d5c1a48'
branch_labels = None
depends_on = None

YEAR = 2026


def upgrade():
    counts = property_tax.load(op.get_bind(), years=[YEAR])
    logger.info(f"Loaded tax year {YEAR}: {counts}")


def downgrade():
    conn = op.get_bind()
    conn.execute(text("DELETE FROM town_property_tax WHERE tax_year = :year"), {"year": YEAR})
    refresh_dependent_views(conn, "town_property_tax")
