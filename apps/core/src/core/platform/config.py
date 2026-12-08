"""Runtime configuration from the environment (12-factor)."""

from __future__ import annotations

import os

_DEFAULT_DATABASE_URL = "postgresql+psycopg://better_farm:better_farm@localhost:5432/better_farm"


def database_url() -> str:
    return os.getenv("DATABASE_URL", _DEFAULT_DATABASE_URL)
