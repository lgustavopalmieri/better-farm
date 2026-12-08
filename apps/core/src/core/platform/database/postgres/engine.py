"""Engine construction. The schema is built by migrations (Alembic), not from metadata."""

from __future__ import annotations

from sqlalchemy import Engine, create_engine


def create_db_engine(url: str) -> Engine:
    return create_engine(url)
