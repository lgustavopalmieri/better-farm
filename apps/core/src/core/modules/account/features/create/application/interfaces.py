"""Application-layer ports for create-account: the persistence repositories, the
transactional context, and the unit of work. Adapters in ``outbound`` implement them.
"""

from __future__ import annotations

from typing import Protocol

from core.modules.account.entity import Account
from core.modules.membership.entity import Membership
from core.modules.user.entity import User
from core.shared.outbox import EventOutbox
from core.shared.unit_of_work import UnitOfWork
from core.shared.value_objects.email import Email


class AccountRepository(Protocol):
    def add(self, account: Account) -> None: ...


class UserRepository(Protocol):
    def email_exists(self, email: Email) -> bool: ...

    def add(self, user: User) -> None: ...


class MembershipRepository(Protocol):
    def add(self, membership: Membership) -> None: ...


class CreateAccountContext(Protocol):
    """The writes available inside one transaction, including the outbox (ADR-0005)."""

    accounts: AccountRepository
    users: UserRepository
    memberships: MembershipRepository
    outbox: EventOutbox


# The transaction shape is the generic shared port; only the context is feature-specific.
CreateAccountUnitOfWork = UnitOfWork[CreateAccountContext]
