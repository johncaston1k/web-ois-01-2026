"""Согласовать название таблицы с AuthSession."""
from alembic import op

revision = "6200abcd1234"
down_revision = "7222c5e25ea9"


def upgrade():
    op.rename_table("session", "sessions")


def downgrade():
    op.rename_table("sessions", "session")
