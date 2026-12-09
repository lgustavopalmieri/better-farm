"""Aggregates every table module onto the shared metadata and re-exports the tables.

Importing this package registers all tables (so ``metadata.create_all`` and Alembic see
them); add a new context as its own file here.
"""

from core.platform.database.postgres.metadata import (
    IDENTITY_SCHEMA,
    PLATFORM_SCHEMA,
    metadata,
)
from core.platform.database.postgres.tables.identity import (
    ACTIVATION_TOKEN_HASH_UNIQUE,
    USERS_EMAIL_UNIQUE,
    accounts,
    activation_tokens,
    memberships,
    users,
)
from core.platform.database.postgres.tables.outbox import outbox

__all__ = [
    "ACTIVATION_TOKEN_HASH_UNIQUE",
    "IDENTITY_SCHEMA",
    "PLATFORM_SCHEMA",
    "USERS_EMAIL_UNIQUE",
    "accounts",
    "activation_tokens",
    "memberships",
    "metadata",
    "outbox",
    "users",
]
