"""SQLAlchemy repository adapters: map the pure domain entities to/from table rows.

They operate on the Connection the unit of work opened, so every write shares one
transaction.
"""

from __future__ import annotations

from sqlalchemy import Connection, insert, select
from sqlalchemy.exc import IntegrityError

from core.modules.account.entity import Account
from core.modules.account.features.create.domain.errors import EmailAlreadyRegistered
from core.modules.membership.entity import Membership
from core.modules.user.entity import User
from core.platform.database.postgres.tables import USERS_EMAIL_UNIQUE, accounts, memberships, users
from core.shared.value_objects.email import Email


def _violated_constraint(error: IntegrityError) -> str | None:
    diagnostics = getattr(error.orig, "diag", None)
    return getattr(diagnostics, "constraint_name", None)


class SqlAlchemyAccountRepository:
    def __init__(self, connection: Connection) -> None:
        self._connection = connection

    def add(self, account: Account) -> None:
        self._connection.execute(
            insert(accounts).values(
                id=account.id,
                name=account.name,
                status=account.status.value,
                created_at=account.created_at,
            )
        )


class SqlAlchemyUserRepository:
    def __init__(self, connection: Connection) -> None:
        self._connection = connection

    def email_exists(self, email: Email) -> bool:
        statement = select(users.c.id).where(users.c.email == email.value)
        return self._connection.execute(statement).first() is not None

    def add(self, user: User) -> None:
        try:
            self._connection.execute(
                insert(users).values(
                    id=user.id,
                    email=user.email.value,
                    name=user.name,
                    status=user.status.value,
                    idp_subject=user.idp_subject,
                    created_at=user.created_at,
                )
            )
        except IntegrityError as error:
            # The DB unique index is the real guard; translate it to the clean domain error
            # so a race (both callers passed the pre-check) still fails as a 409, not a 500.
            if _violated_constraint(error) == USERS_EMAIL_UNIQUE:
                raise EmailAlreadyRegistered(user.email.value) from error
            raise


class SqlAlchemyMembershipRepository:
    def __init__(self, connection: Connection) -> None:
        self._connection = connection

    def add(self, membership: Membership) -> None:
        self._connection.execute(
            insert(memberships).values(
                id=membership.id,
                account_id=membership.account_id,
                user_id=membership.user_id,
                role=membership.role.value,
                status=membership.status.value,
                created_at=membership.created_at,
            )
        )
