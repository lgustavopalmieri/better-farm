"""SQLAlchemy read repository for /me: the caller's account memberships (account name + role).

Scoped to the caller's ``user_id``, so it only ever returns that user's own memberships.
"""

from __future__ import annotations

from uuid import UUID

from sqlalchemy import Connection, select

from core.modules.account.features.me.domain.types import AccountMembership
from core.platform.database.postgres.tables import accounts, memberships


class SqlAlchemyMembershipReadRepository:
    def __init__(self, connection: Connection) -> None:
        self._connection = connection

    def list_for_user(self, user_id: str) -> list[AccountMembership]:
        rows = self._connection.execute(
            select(memberships.c.account_id, accounts.c.name, memberships.c.role)
            .select_from(memberships.join(accounts, accounts.c.id == memberships.c.account_id))
            .where(memberships.c.user_id == UUID(user_id))
            .order_by(accounts.c.name)
        ).all()
        return [
            AccountMembership(
                account_id=str(row.account_id), account_name=row.name, role=row.role
            )
            for row in rows
        ]
