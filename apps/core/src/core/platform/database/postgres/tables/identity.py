"""Tables owned by the Identity & Access context (schema ``identity``)."""

from __future__ import annotations

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Index,
    String,
    Table,
    UniqueConstraint,
)
from sqlalchemy.dialects.postgresql import UUID

from core.platform.database.postgres.metadata import IDENTITY_SCHEMA, metadata

# Named so the repository can translate a violation into a clean domain error.
USERS_EMAIL_UNIQUE = "uq_users_email"
ACTIVATION_TOKEN_HASH_UNIQUE = "uq_activation_tokens_token_hash"

accounts = Table(
    "accounts",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True),
    Column("name", String(120), nullable=False),
    Column("status", String(32), nullable=False),
    Column("created_at", DateTime(timezone=True), nullable=False),
    schema=IDENTITY_SCHEMA,
)

users = Table(
    "users",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True),
    Column("email", String(254), nullable=False),
    Column("name", String(120), nullable=False),
    Column("status", String(32), nullable=False),
    Column("idp_subject", String(255)),
    Column("created_at", DateTime(timezone=True), nullable=False),
    # Safety: the owner email is unique platform-wide, enforced at the DB.
    UniqueConstraint("email", name=USERS_EMAIL_UNIQUE),
    # Performance: look up the user by identity-provider subject on login/refresh.
    Index("ix_users_idp_subject", "idp_subject"),
    schema=IDENTITY_SCHEMA,
)

memberships = Table(
    "memberships",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True),
    Column(
        "account_id",
        UUID(as_uuid=True),
        ForeignKey(f"{IDENTITY_SCHEMA}.accounts.id"),
        nullable=False,
    ),
    Column(
        "user_id",
        UUID(as_uuid=True),
        ForeignKey(f"{IDENTITY_SCHEMA}.users.id"),
        nullable=False,
    ),
    Column("role", String(64), nullable=False),
    Column("status", String(32), nullable=False),
    Column("created_at", DateTime(timezone=True), nullable=False),
    # Safety: one membership per (account, user). Backs lookups by account_id (prefix).
    UniqueConstraint("account_id", "user_id", name="uq_memberships_account_user"),
    # Performance: reverse lookup "which accounts does this user belong to".
    Index("ix_memberships_user_id", "user_id"),
    schema=IDENTITY_SCHEMA,
)

# Single-use activation secrets. Only the hash is stored; the raw token is emailed once and
# authorizes the set-password step. ``consumed_at`` makes a token single-use.
activation_tokens = Table(
    "activation_tokens",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True),
    Column(
        "user_id",
        UUID(as_uuid=True),
        ForeignKey(f"{IDENTITY_SCHEMA}.users.id"),
        nullable=False,
    ),
    Column("token_hash", String(64), nullable=False),
    Column("expires_at", DateTime(timezone=True), nullable=False),
    Column("consumed_at", DateTime(timezone=True)),
    Column("created_at", DateTime(timezone=True), nullable=False),
    # Safety: a presented token maps to at most one record; lookup is by this hash.
    UniqueConstraint("token_hash", name=ACTIVATION_TOKEN_HASH_UNIQUE),
    # Performance: find a user's outstanding token when (re)issuing on account.created.
    Index("ix_activation_tokens_user_id", "user_id"),
    schema=IDENTITY_SCHEMA,
)
