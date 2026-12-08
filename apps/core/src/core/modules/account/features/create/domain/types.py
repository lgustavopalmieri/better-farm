"""Data contracts for the create-account slice: input, output, and the built result.

Persistence/IdP ports belong to the application layer, not here.
"""

from __future__ import annotations

from dataclasses import dataclass

from core.modules.account.entity import Account, AccountId
from core.modules.membership.entity import Membership
from core.modules.user.entity import User, UserId
from core.shared.event import DomainEvent


@dataclass(frozen=True)
class CreateAccountInput:
    # No password: it is set later against the IdP.
    account_name: str
    owner_email: str
    owner_name: str


@dataclass(frozen=True)
class CreateAccountOutput:
    account_id: AccountId
    owner_user_id: UserId
    owner_email: str
    account_status: str
    owner_status: str


@dataclass(frozen=True)
class AccountRegistration:
    account: Account
    owner: User
    membership: Membership
    events: tuple[DomainEvent, ...]
