"""Postgres Testcontainers fixtures.

``postgres_engine`` is session-scoped: it starts one container and builds the schema by
running the **real Alembic migrations** (dev/prod parity — the suite exercises exactly what
production applies). ``db`` is function-scoped and truncates every table so each test starts
clean.
"""

from __future__ import annotations

from collections.abc import Iterator

import pytest
from alembic import command
from sqlalchemy import Engine, text
from testcontainers.community.postgres import PostgresContainer

from core.platform.database.postgres.engine import create_db_engine
from core.platform.database.postgres.migration import make_alembic_config
from core.platform.database.postgres.tables import IDENTITY_SCHEMA, PLATFORM_SCHEMA


@pytest.fixture(scope="session")
def postgres_engine() -> Iterator[Engine]:
    with PostgresContainer("postgres:16-alpine", driver="psycopg") as container:
        url = container.get_connection_url()
        command.upgrade(make_alembic_config(url), "head")
        engine = create_db_engine(url)
        try:
            yield engine
        finally:
            engine.dispose()


@pytest.fixture
def db(postgres_engine: Engine) -> Engine:
    with postgres_engine.begin() as connection:
        connection.execute(
            text(
                f"TRUNCATE {PLATFORM_SCHEMA}.outbox, {IDENTITY_SCHEMA}.activation_tokens, "
                f"{IDENTITY_SCHEMA}.memberships, {IDENTITY_SCHEMA}.users, "
                f"{IDENTITY_SCHEMA}.accounts RESTART IDENTITY CASCADE"
            )
        )
    return postgres_engine
