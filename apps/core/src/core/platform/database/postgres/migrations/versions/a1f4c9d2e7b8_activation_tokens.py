"""activation tokens

Revision ID: a1f4c9d2e7b8
Revises: 86707eee064b
Create Date: 2026-12-09 09:15:00.000000

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "a1f4c9d2e7b8"
down_revision: Union[str, Sequence[str], None] = "86707eee064b"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "activation_tokens",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("user_id", sa.UUID(), nullable=False),
        sa.Column("token_hash", sa.String(length=64), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("consumed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["identity.users.id"],
            name=op.f("fk_activation_tokens_user_id_users"),
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_activation_tokens")),
        sa.UniqueConstraint("token_hash", name="uq_activation_tokens_token_hash"),
        schema="identity",
    )
    op.create_index(
        "ix_activation_tokens_user_id",
        "activation_tokens",
        ["user_id"],
        unique=False,
        schema="identity",
    )


def downgrade() -> None:
    op.drop_index(
        "ix_activation_tokens_user_id", table_name="activation_tokens", schema="identity"
    )
    op.drop_table("activation_tokens", schema="identity")
