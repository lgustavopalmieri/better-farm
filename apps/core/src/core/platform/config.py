"""Runtime configuration from the environment (12-factor)."""

from __future__ import annotations

import os

_DEFAULT_DATABASE_URL = "postgresql+psycopg://better_farm:better_farm@localhost:5432/better_farm"
_DEFAULT_OPENFGA_API_URL = "http://localhost:8080"
_DEFAULT_OPENFGA_STORE_NAME = "better-farm"
_DEFAULT_ACTIVATION_BASE_URL = "http://localhost:3000"


def database_url() -> str:
    return os.getenv("DATABASE_URL", _DEFAULT_DATABASE_URL)


def authorization_api_url() -> str:
    return os.getenv("OPENFGA_API_URL", _DEFAULT_OPENFGA_API_URL)


def authorization_store_name() -> str:
    return os.getenv("OPENFGA_STORE_NAME", _DEFAULT_OPENFGA_STORE_NAME)


def activation_base_url() -> str:
    """Base URL of the web app that hosts the set-password page linked in the email."""
    return os.getenv("ACTIVATION_BASE_URL", _DEFAULT_ACTIVATION_BASE_URL)
