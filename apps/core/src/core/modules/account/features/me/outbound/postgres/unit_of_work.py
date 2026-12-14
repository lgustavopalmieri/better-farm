"""SQLAlchemy read-only unit of work for /me (``engine.connect()``, no write transaction)."""

from __future__ import annotations

from typing import Any

from sqlalchemy import Connection, Engine

from core.modules.account.features.me.outbound.postgres.repositories import (
    SqlAlchemyMembershipReadRepository,
)


class _Context:
    def __init__(self, connection: Connection) -> None:
        self.memberships = SqlAlchemyMembershipReadRepository(connection)


class SqlAlchemyMeUnitOfWork:
    def __init__(self, engine: Engine) -> None:
        self._engine = engine
        self._connection: Any = None

    def __enter__(self) -> _Context:
        self._connection = self._engine.connect()
        return _Context(self._connection.__enter__())

    def __exit__(self, exc_type: object, exc: object, tb: object) -> bool | None:
        return self._connection.__exit__(exc_type, exc, tb)
