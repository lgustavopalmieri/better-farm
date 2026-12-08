"""SQLAlchemy unit of work for create-account.

Wraps ``engine.begin()``: entering opens a transaction and exposes the repositories +
outbox bound to that connection; exiting commits on success and rolls back on error — the
shared ``UnitOfWork`` contract.
"""

from __future__ import annotations

from typing import Any

from sqlalchemy import Connection, Engine

from core.modules.account.features.create.outbound.postgres.outbox import SqlAlchemyOutbox
from core.modules.account.features.create.outbound.postgres.repositories import (
    SqlAlchemyAccountRepository,
    SqlAlchemyMembershipRepository,
    SqlAlchemyUserRepository,
)


class _Context:
    def __init__(self, connection: Connection) -> None:
        self.accounts = SqlAlchemyAccountRepository(connection)
        self.users = SqlAlchemyUserRepository(connection)
        self.memberships = SqlAlchemyMembershipRepository(connection)
        self.outbox = SqlAlchemyOutbox(connection)


class SqlAlchemyCreateAccountUnitOfWork:
    def __init__(self, engine: Engine) -> None:
        self._engine = engine
        self._transaction: Any = None

    def __enter__(self) -> _Context:
        self._transaction = self._engine.begin()
        connection = self._transaction.__enter__()
        return _Context(connection)

    def __exit__(self, exc_type: object, exc: object, tb: object) -> bool | None:
        return self._transaction.__exit__(exc_type, exc, tb)
