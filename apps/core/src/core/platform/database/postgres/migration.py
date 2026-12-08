"""Programmatic access to the Alembic runner, using the same config the CLI uses.

Reused by the integration tests (apply migrations to a Testcontainers DB) and available to
a deploy/one-off migration entrypoint. ``%(here)s`` in the ini resolves the script location
and sys-path relative to the ini itself, so this works from any working directory.
"""

from __future__ import annotations

from pathlib import Path

from alembic.config import Config

_ALEMBIC_INI = Path(__file__).parent / "alembic.ini"


def make_alembic_config(url: str) -> Config:
    config = Config(str(_ALEMBIC_INI))
    config.set_main_option("sqlalchemy.url", url)
    return config
