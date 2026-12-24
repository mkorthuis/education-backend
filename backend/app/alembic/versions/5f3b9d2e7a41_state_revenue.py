"""New Hampshire's General Fund and Education Trust Fund revenue by source

For the state share page's model, which asks how much each of the state's own revenue sources would have to
raise if the state paid a larger share of school costs:

- state_revenue_source: each source, how it grows (kind: a tax rate, sales alone, or fixed), its rate and
  base, the law that sets it, the state's part of any increase where the law shares it (towns get 30% of
  added meals and rooms tax), and where the rate was read
- state_revenue: each source's revenue per fiscal year, by fund (General Fund, Education Trust Fund) where
  the state reports the split, what the rate raised before others' shares were taken out where that differs,
  with its status and where it was read

Every source and year in app/alembic/config/state_revenue_config.yaml is loaded.

Revision ID: 5f3b9d2e7a41
Revises: 2e1149bd7c4f
Create Date: 2026-12-06 12:00:00.000000

"""
from alembic import op
import logging

from app.etl import state_revenue

logger = logging.getLogger('alembic.runtime.migration')

# revision identifiers, used by Alembic.
revision = '5f3b9d2e7a41'
down_revision = '2e1149bd7c4f'
branch_labels = None
depends_on = None


def upgrade():
    logger.info("Starting state revenue migration upgrade")

    op.execute(
        """
        CREATE TABLE state_revenue_source (
            id SERIAL PRIMARY KEY,
            code VARCHAR(40) NOT NULL,
            name VARCHAR(150) NOT NULL,
            kind VARCHAR(10) NOT NULL,
            rate NUMERIC(12,4),
            rate_unit VARCHAR(30),
            rate_text TEXT,
            base_text TEXT,
            citation TEXT,
            state_share_of_increase NUMERIC(5,2),
            source_url TEXT,
            note TEXT,
            display_order SMALLINT NOT NULL,
            date_created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            date_updated TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            CONSTRAINT unique_state_revenue_source_code UNIQUE (code),
            CONSTRAINT check_state_revenue_source_kind CHECK (kind IN ('rate', 'volume', 'fixed'))
        )
        """
    )
    op.execute(
        """
        CREATE TABLE state_revenue (
            id SERIAL PRIMARY KEY,
            state_revenue_source_id_fk INTEGER NOT NULL,
            fiscal_year SMALLINT NOT NULL,
            status VARCHAR(10) NOT NULL,
            general_fund NUMERIC(15,2),
            education_trust_fund NUMERIC(15,2),
            total NUMERIC(15,2) NOT NULL,
            rate_base_total NUMERIC(15,2),
            source_url TEXT,
            note TEXT,
            date_created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            date_updated TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            CONSTRAINT fk_state_revenue_source FOREIGN KEY (state_revenue_source_id_fk) REFERENCES state_revenue_source(id) ON DELETE CASCADE,
            CONSTRAINT unique_state_revenue_year UNIQUE (state_revenue_source_id_fk, fiscal_year),
            CONSTRAINT check_state_revenue_status CHECK (status IN ('actual', 'unaudited', 'budget', 'estimate'))
        )
        """
    )
    for table in ("state_revenue_source", "state_revenue"):
        op.execute(
            f"""
            CREATE TRIGGER trigger_update_{table}_timestamp
            BEFORE UPDATE ON {table}
            FOR EACH ROW EXECUTE FUNCTION update_date_updated_column()
            """
        )

    state_revenue.load(op.get_bind())

    logger.info("State revenue migration upgrade completed successfully")


def downgrade():
    for table in ("state_revenue", "state_revenue_source"):
        op.execute(f"DROP TABLE IF EXISTS {table} CASCADE")
