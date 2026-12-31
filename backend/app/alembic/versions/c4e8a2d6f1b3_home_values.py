"""Home values from Zillow

town_home_value and state_home_value: Zillow's Home Value Index, the typical value of a home in each town by month
(March 2000 to November 2026), and the state's for the months in the config. New Hampshire's rows of Zillow's file of
cities, downloaded 2026-12-31. See app/etl/home_value.py.

Revision ID: c4e8a2d6f1b3
Revises: b7d2f4a90c31
Create Date: 2026-12-31 11:00:00.000000

"""
from alembic import op
import logging

from app.etl import home_value

logger = logging.getLogger('alembic.runtime.migration')

# revision identifiers, used by Alembic.
revision = 'c4e8a2d6f1b3'
down_revision = 'b7d2f4a90c31'
branch_labels = None
depends_on = None

TIMESTAMPS = """
    date_created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    date_updated TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP"""


def upgrade():
    # Values are whole dollars; a month is its last day, as Zillow heads its columns
    op.execute(f"""
        CREATE TABLE town_home_value (
            id SERIAL PRIMARY KEY,
            town_id_fk INTEGER NOT NULL,
            month DATE NOT NULL,
            value INTEGER NOT NULL CHECK (value > 0),{TIMESTAMPS},
            CONSTRAINT fk_town_home_value_town FOREIGN KEY (town_id_fk) REFERENCES town(id) ON DELETE CASCADE,
            CONSTRAINT unique_town_home_value UNIQUE (town_id_fk, month)
        )
    """)
    op.execute("CREATE INDEX idx_town_home_value_month ON town_home_value(month)")
    op.execute(f"""
        CREATE TABLE state_home_value (
            id SERIAL PRIMARY KEY,
            month DATE NOT NULL,
            value INTEGER NOT NULL CHECK (value > 0),
            source_url TEXT NOT NULL,{TIMESTAMPS},
            CONSTRAINT unique_state_home_value UNIQUE (month)
        )
    """)
    for table in (home_value.TOWN_TABLE, home_value.STATE_TABLE):
        op.execute(f"""
            CREATE TRIGGER trigger_update_{table}_timestamp BEFORE UPDATE ON {table}
            FOR EACH ROW EXECUTE FUNCTION update_date_updated_column()
        """)
    logger.info(f"Loaded home values: {home_value.load(op.get_bind())}")


def downgrade():
    op.execute("DROP TABLE IF EXISTS state_home_value")
    op.execute("DROP TABLE IF EXISTS town_home_value")
