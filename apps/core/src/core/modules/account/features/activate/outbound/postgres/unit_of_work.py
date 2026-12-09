"""SQLAlchemy unit of work for activate-owner.

Wraps ``engine.begin()``: entering opens a transaction and exposes the activation-token and
owner repositories bound to that connection; exiting commits on success and rolls back on
error — the shared ``UnitOfWork`` contract.
"""

from __future__ import annotations

from typing import Any

from sqlalchemy import Connection, Engine

from core.modules.account.features.activate.outbound.postgres.repositories import (
    SqlAlchemyActivationTokenRepository,
    SqlAlchemyOwnerActivationRepository,
)


class _Context:
    def __init__(self, connection: Connection) -> None:
        self.tokens = SqlAlchemyActivationTokenRepository(connection)
        self.owners = SqlAlchemyOwnerActivationRepository(connection)


class SqlAlchemyActivateOwnerUnitOfWork:
    def __init__(self, engine: Engine) -> None:
        self._engine = engine
        self._transaction: Any = None

    def __enter__(self) -> _Context:
        self._transaction = self._engine.begin()
        connection = self._transaction.__enter__()
        return _Context(connection)

    def __exit__(self, exc_type: object, exc: object, tb: object) -> bool | None:
        return self._transaction.__exit__(exc_type, exc, tb)
