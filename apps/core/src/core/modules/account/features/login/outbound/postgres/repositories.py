"""SQLAlchemy repository for the login slice: read the authenticating user by subject.

It operates on the Connection the read-only unit of work opened and returns the user's status
so the use case can enforce the active-user rule. The identity provider holds the password;
this read owns only the status gate.
"""

from __future__ import annotations

from sqlalchemy import Connection, select

from core.modules.account.features.login.application.interfaces import AuthenticatingUser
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
