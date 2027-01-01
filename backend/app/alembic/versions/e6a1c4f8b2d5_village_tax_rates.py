"""Village district tax rates

town_village_tax_rate: the rates of the fire, water and other districts in a town that tax only the property inside
them, for tax years 2025 and 2026. See app/etl/village_tax.py.

Revision ID: e6a1c4f8b2d5
Revises: d5f9b3e7a2c4
Create Date: 2026-12-31 13:30:00.000000

"""
from alembic import op
import logging

from app.etl import village_tax

logger = logging.getLogger('alembic.runtime.migration')

# revision identifiers, used by Alembic.
revision = 'e6a1c4f8b2d5'
down_revision = 'd5f9b3e7a2c4'
branch_labels = None
depends_on = None


def upgrade():
    op.execute("""
        CREATE TABLE town_village_tax_rate (
            id SERIAL PRIMARY KEY,
            town_id_fk INTEGER NOT NULL,
            tax_year INTEGER NOT NULL,
            name VARCHAR(100) NOT NULL,
            dra_name VARCHAR(100) NOT NULL,
            rate NUMERIC(8, 2) NOT NULL,
            apportioned BOOLEAN NOT NULL,
            date_rate_set DATE NOT NULL,
            date_created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            date_updated TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            CONSTRAINT fk_town_village_tax_rate_town FOREIGN KEY (town_id_fk) REFERENCES town(id),
            CONSTRAINT unique_town_village_tax_rate UNIQUE (town_id_fk, tax_year, dra_name)
        )
    """)
    op.execute("""
        CREATE TRIGGER trigger_update_town_village_tax_rate_timestamp BEFORE UPDATE ON town_village_tax_rate
        FOR EACH ROW EXECUTE FUNCTION update_date_updated_column()
    """)
    logger.info(f"Loaded village district tax rates: {village_tax.load(op.get_bind())}")


def downgrade():
    op.execute("DROP TABLE IF EXISTS town_village_tax_rate")
