from __future__ import annotations

import pytest
from alembic import command
from sqlalchemy import inspect
from testcontainers.community.postgres import PostgresContainer

from core.platform.database.postgres.engine import create_db_engine
from core.platform.database.postgres.migration import make_alembic_config

pytestmark = pytest.mark.integration


def test_migrations_apply_match_the_metadata_and_reverse_cleanly():
    with PostgresContainer("postgres:16-alpine", driver="psycopg") as container:
        url = container.get_connection_url()
        config = make_alembic_config(url)
        engine = create_db_engine(url)

        command.upgrade(config, "head")

        inspector = inspect(engine)
        assert set(inspector.get_table_names(schema="identity")) == {
            "accounts",
            "users",
            "memberships",
            "activation_tokens",
        }
        assert inspector.get_table_names(schema="platform") == ["outbox"]

        # No pending autogenerate diff: the head migration and the table metadata agree.
        command.check(config)

        command.downgrade(config, "base")
        schemas = set(inspect(engine).get_schema_names())
        assert "identity" not in schemas
        assert "platform" not in schemas

        engine.dispose()
