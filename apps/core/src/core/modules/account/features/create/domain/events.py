"""The ``account.created`` event.

Emitted when an account is created with its owner user (pending activation). A listener
reacts to it to provision the owner's IdP credential and send the invitation email.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from core.modules.account.entity import AccountId
from core.modules.user.entity import UserId
from core.shared.event import DomainEvent

ACCOUNT_CREATED = "account.created"


@dataclass(frozen=True, kw_only=True)
class AccountCreated(DomainEvent):
    account_id: AccountId
    owner_user_id: UserId
    owner_email: str
    owner_name: str


def make_account_created(
    *,
    account_id: AccountId,
    owner_user_id: UserId,
    owner_email: str,
    owner_name: str,
    occurred_at: datetime,
) -> AccountCreated:
    return AccountCreated(
        event_name=ACCOUNT_CREATED,
        occurred_at=occurred_at,
        account_id=account_id,
        owner_user_id=owner_user_id,
        owner_email=owner_email,
        owner_name=owner_name,
    )
