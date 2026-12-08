"""The single shared MetaData and schema names. Table modules register on this metadata;
Alembic autogenerates against it. Deterministic constraint/index names (naming convention)
keep migrations stable and let code match a violated constraint by name.
"""

from __future__ import annotations

from sqlalchemy import MetaData

IDENTITY_SCHEMA = "identity"
PLATFORM_SCHEMA = "platform"

NAMING_CONVENTION = {
    "ix": "ix_%(table_name)s_%(column_0_name)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}

metadata = MetaData(naming_convention=NAMING_CONVENTION)
