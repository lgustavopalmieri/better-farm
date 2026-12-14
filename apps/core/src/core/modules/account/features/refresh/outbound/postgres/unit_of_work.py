"""SQLAlchemy read-only unit of work for refresh.

Refresh only reads the user's status, so this opens a plain connection (``engine.connect()``),
not a write transaction; it still honors the shared ``UnitOfWork`` contract — exiting closes
the connection.
"""

from __future__ import annotations

from typing import Any

from sqlalchemy import Connection, Engine

from core.modules.account.features.refresh.outbound.postgres.repositories import (
    SqlAlchemyAuthenticatingUserRepository,
)


class _Context:
    def __init__(self, connection: Connection) -> None:
        self.users = SqlAlchemyAuthenticatingUserRepository(connection)


class SqlAlchemyRefreshUnitOfWork:
    def __init__(self, engine: Engine) -> None:
        self._engine = engine
        self._connection: Any = None

    def __enter__(self) -> _Context:
        self._connection = self._engine.connect()
        return _Context(self._connection.__enter__())

    def __exit__(self, exc_type: object, exc: object, tb: object) -> bool | None:
        return self._connection.__exit__(exc_type, exc, tb)
