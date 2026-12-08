"""Factories for account-domain test data (input and entities)."""

from __future__ import annotations

from datetime import UTC, datetime
from uuid import uuid4

from core.modules.account.entity import Account, AccountId, AccountStatus
from core.modules.account.features.create.domain.types import CreateAccountInput
from core.modules.membership.entity import Membership, MembershipId, MembershipStatus
from core.modules.role.entity import Role
from core.modules.user.entity import User, UserId, UserStatus
from core.shared.value_objects.email import Email

_NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


def create_account_input(**overrides: str) -> CreateAccountInput:
    data = {
        "account_name": "Sitio Boa Vista",
        "owner_email": "maria@farm.com",
        "owner_name": "Maria",
    }
    data.update(overrides)
    return CreateAccountInput(**data)


def account(**overrides: object) -> Account:
    data: dict[str, object] = {
        "id": AccountId(uuid4()),
        "name": "Sitio Boa Vista",
        "status": AccountStatus.ACTIVE,
        "created_at": _NOW,
    }
    data.update(overrides)
    return Account(**data)  # type: ignore[arg-type]


def user(**overrides: object) -> User:
    data: dict[str, object] = {
        "id": UserId(uuid4()),
        "email": Email.parse("maria@farm.com"),
        "name": "Maria",
        "status": UserStatus.PENDING_ACTIVATION,
        "created_at": _NOW,
    }
    data.update(overrides)
    return User(**data)  # type: ignore[arg-type]


def membership(**overrides: object) -> Membership:
    data: dict[str, object] = {
        "id": MembershipId(uuid4()),
        "account_id": AccountId(uuid4()),
        "user_id": UserId(uuid4()),
        "role": Role.OWNER,
        "status": MembershipStatus.ACTIVE,
        "created_at": _NOW,
    }
    data.update(overrides)
    return Membership(**data)  # type: ignore[arg-type]
