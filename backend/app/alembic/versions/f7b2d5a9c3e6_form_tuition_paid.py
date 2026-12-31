"""Tuition districts pay, from the DOE-25 forms

form_tuition_paid: what each district pays other districts and schools for its students, by program and kind of
school, for FY2016 to FY2026. See app/etl/form_tuition.py.

Revision ID: f7b2d5a9c3e6
Revises: e6a1c4f8b2d5
Create Date: 2026-12-31 15:00:00.000000

"""
from alembic import op
import logging

from app.etl import form_tuition

logger = logging.getLogger('alembic.runtime.migration')

# revision identifiers, used by Alembic.
revision = 'f7b2d5a9c3e6'
down_revision = 'e6a1c4f8b2d5'
branch_labels = None
depends_on = None


def upgrade():
    op.execute("""
        CREATE TABLE form_tuition_paid (
            id SERIAL PRIMARY KEY,
            doe_form_id_fk INTEGER NOT NULL,
            program VARCHAR(20) NOT NULL,
            paid_to VARCHAR(30) NOT NULL,
            amount NUMERIC(14, 2) NOT NULL,
            date_created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            date_updated TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            CONSTRAINT fk_form_tuition_paid_form FOREIGN KEY (doe_form_id_fk) REFERENCES doe_form(id) ON DELETE CASCADE,
            CONSTRAINT unique_form_tuition_paid UNIQUE (doe_form_id_fk, program, paid_to)
        )
    """)
    op.execute("""
        CREATE TRIGGER trigger_update_form_tuition_paid_timestamp BEFORE UPDATE ON form_tuition_paid
        FOR EACH ROW EXECUTE FUNCTION update_date_updated_column()
    """)
    logger.info(f"Loaded tuition paid from DOE-25 forms: {form_tuition.load(op.get_bind())}")


def downgrade():
    op.execute("DROP TABLE IF EXISTS form_tuition_paid")
