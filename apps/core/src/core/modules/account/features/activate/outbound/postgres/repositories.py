"""SQLAlchemy repository adapters for the activate slice.

They operate on the Connection the unit of work opened, so the token consume and the user
activation share one transaction.
"""

from __future__ import annotations

from datetime import datetime
from uuid import UUID

from sqlalchemy import Connection, select, update

from core.modules.account.features.activate.application.interfaces import (
    OwnerActivationView,
    StoredActivationToken,
)
from core.modules.user.entity import UserStatus
from core.platform.database.postgres.tables import activation_tokens, memberships, users


class SqlAlchemyActivationTokenRepository:
    def __init__(self, connection: Connection) -> None:
        self._connection = connection

    def find_by_hash(self, token_hash: str) -> StoredActivationToken | None:
        row = self._connection.execute(
            select(
                activation_tokens.c.id,
                activation_tokens.c.user_id,
                activation_tokens.c.expires_at,
                activation_tokens.c.consumed_at,
            ).where(activation_tokens.c.token_hash == token_hash)
        ).first()
        if row is None:
            return None
        return StoredActivationToken(
            id=row.id,
            user_id=row.user_id,
            expires_at=row.expires_at,
            consumed_at=row.consumed_at,
        )

    def consume(self, token_id: UUID, consumed_at: datetime) -> bool:
        result = self._connection.execute(
            update(activation_tokens)
            .where(
                activation_tokens.c.id == token_id,
                activation_tokens.c.consumed_at.is_(None),
            )
            .values(consumed_at=consumed_at)
        )
        return result.rowcount == 1


class SqlAlchemyOwnerActivationRepository:
    def __init__(self, connection: Connection) -> None:
        self._connection = connection

    def find_owner_for_activation(self, user_id: UUID) -> OwnerActivationView | None:
        row = self._connection.execute(
            select(
                users.c.id,
                users.c.email,
                users.c.name,
                users.c.status,
                memberships.c.account_id,
            )
            .select_from(users.join(memberships, memberships.c.user_id == users.c.id))
            .where(users.c.id == user_id)
        ).first()
        if row is None:
            return None
        return OwnerActivationView(
            user_id=row.id,
            account_id=row.account_id,
            email=row.email,
            name=row.name,
            status=row.status,
        )

    def activate(self, user_id: UUID, *, subject: str) -> None:
        self._connection.execute(
            update(users)
            .where(users.c.id == user_id)
            .values(status=UserStatus.ACTIVE.value, idp_subject=subject)
        )
