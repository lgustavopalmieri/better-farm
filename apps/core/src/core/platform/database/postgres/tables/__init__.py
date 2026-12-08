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
    USERS_EMAIL_UNIQUE,
    accounts,
    memberships,
    users,
)
from core.platform.database.postgres.tables.outbox import outbox

__all__ = [
    "IDENTITY_SCHEMA",
    "PLATFORM_SCHEMA",
    "USERS_EMAIL_UNIQUE",
    "accounts",
    "memberships",
    "metadata",
    "outbox",
    "users",
]
