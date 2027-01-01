"""Cost per pupil from the DOE-25 forms

doe_form_cost_per_pupil: the cost per pupil each district's DOE-25 works out at its end, for the years the state hasn't
published (FY2026). district_cost_per_pupil stays the state's own figures. See app/etl/doe_form_cost_per_pupil.py.

Revision ID: d5f9b3e7a2c4
Revises: c4e8a2d6f1b3
Create Date: 2026-12-31 11:30:00.000000

"""
from alembic import op
import logging

from app.etl import doe_form_cost_per_pupil

logger = logging.getLogger('alembic.runtime.migration')

# revision identifiers, used by Alembic.
revision = 'd5f9b3e7a2c4'
down_revision = 'c4e8a2d6f1b3'
branch_labels = None
depends_on = None


def upgrade():
    # A level's cost is null where the district doesn't have the level. Each level's membership is in doe_form_adm; the total
    # here is the one the cost is divided by, which the state adjusts for some districts
    op.execute("""
        CREATE TABLE doe_form_cost_per_pupil (
            id SERIAL PRIMARY KEY,
            doe_form_id_fk INTEGER NOT NULL,
            elementary NUMERIC(12, 2),
            middle NUMERIC(12, 2),
            high NUMERIC(12, 2),
            total NUMERIC(12, 2) NOT NULL,
            adm_total NUMERIC(10, 2) NOT NULL,
            date_created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            date_updated TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            CONSTRAINT fk_doe_form_cost_per_pupil_form FOREIGN KEY (doe_form_id_fk) REFERENCES doe_form(id) ON DELETE CASCADE,
            CONSTRAINT unique_doe_form_cost_per_pupil UNIQUE (doe_form_id_fk)
        )
    """)
    op.execute("""
        CREATE TRIGGER trigger_update_doe_form_cost_per_pupil_timestamp BEFORE UPDATE ON doe_form_cost_per_pupil
        FOR EACH ROW EXECUTE FUNCTION update_date_updated_column()
    """)
    logger.info(f"Loaded cost per pupil from DOE-25 forms: {doe_form_cost_per_pupil.load(op.get_bind())}")


def downgrade():
    op.execute("DROP TABLE IF EXISTS doe_form_cost_per_pupil")
