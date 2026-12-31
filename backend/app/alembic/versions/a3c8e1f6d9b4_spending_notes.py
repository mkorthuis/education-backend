"""Notes about districts' spending

district_spending_note: what a district's DOE-25 can't say about its spending, written by hand with its source, and
where the students it pays tuition for go. See app/etl/spending_notes.py.

Revision ID: a3c8e1f6d9b4
Revises: f7b2d5a9c3e6
Create Date: 2026-12-31 16:30:00.000000

"""
from alembic import op
import logging

from app.etl import spending_notes

logger = logging.getLogger('alembic.runtime.migration')

# revision identifiers, used by Alembic.
revision = 'a3c8e1f6d9b4'
down_revision = 'f7b2d5a9c3e6'
branch_labels = None
depends_on = None


def upgrade():
    op.execute("""
        CREATE TABLE district_spending_note (
            id SERIAL PRIMARY KEY,
            district_id_fk INTEGER NOT NULL,
            kind VARCHAR(10) NOT NULL CHECK (kind IN ('note', 'tuition')),
            year INTEGER NOT NULL,
            text TEXT NOT NULL,
            source TEXT NOT NULL,
            date_checked DATE NOT NULL,
            date_created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            date_updated TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            CONSTRAINT fk_district_spending_note_district FOREIGN KEY (district_id_fk) REFERENCES district(id)
        )
    """)
    op.execute("CREATE INDEX idx_district_spending_note_district ON district_spending_note (district_id_fk, year)")
    op.execute("""
        CREATE TRIGGER trigger_update_district_spending_note_timestamp BEFORE UPDATE ON district_spending_note
        FOR EACH ROW EXECUTE FUNCTION update_date_updated_column()
    """)
    logger.info(f"Loaded spending notes: {spending_notes.load(op.get_bind())}")


def downgrade():
    op.execute("DROP TABLE IF EXISTS district_spending_note")
