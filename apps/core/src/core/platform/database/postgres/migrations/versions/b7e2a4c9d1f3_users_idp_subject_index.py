"""users idp_subject lookup index

Revision ID: b7e2a4c9d1f3
Revises: a1f4c9d2e7b8
Create Date: 2026-12-10 10:00:00.000000

"""
from typing import Sequence, Union

from alembic import op

revision: str = "b7e2a4c9d1f3"
down_revision: Union[str, Sequence[str], None] = "a1f4c9d2e7b8"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_index(
        "ix_users_idp_subject",
        "users",
        ["idp_subject"],
        unique=False,
        schema="identity",
    )


def downgrade() -> None:
    op.drop_index("ix_users_idp_subject", table_name="users", schema="identity")
