"""SQLAlchemy repository for the refresh slice: read the authenticating user by subject.

It operates on the Connection the read-only unit of work opened and returns the user's status
so the use case can enforce the active-user rule when extending a session.
"""

from __future__ import annotations

from sqlalchemy import Connection, select

from core.modules.account.features.refresh.application.interfaces import AuthenticatingUser
from core.platform.database.postgres.tables import users


class SqlAlchemyAuthenticatingUserRepository:
    def __init__(self, connection: Connection) -> None:
        self._connection = connection

    def find_by_subject(self, subject: str) -> AuthenticatingUser | None:
        row = self._connection.execute(
            select(users.c.id, users.c.status).where(users.c.idp_subject == subject)
        ).first()
        if row is None:
            return None
        return AuthenticatingUser(user_id=row.id, status=row.status)
