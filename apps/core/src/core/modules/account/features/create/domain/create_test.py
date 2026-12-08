from datetime import UTC, datetime
from uuid import UUID

import pytest

from core.modules.account.entity import AccountStatus
from core.modules.account.features.create.domain.create import register_account
from core.modules.account.features.create.domain.errors import (
    AccountNameRequiredError,
    OwnerEmailRequiredError,
    OwnerNameRequiredError,
)
from core.modules.account.features.create.domain.events import AccountCreated
from core.modules.account.features.create.domain.types import CreateAccountInput
from core.modules.membership.entity import MembershipStatus
from core.modules.role.entity import Role
from core.modules.user.entity import UserStatus
from core.shared.value_objects.email import InvalidEmailError

FIXED_NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


class FakeClock:
    def __init__(self, moment: datetime) -> None:
        self._moment = moment

    def now(self) -> datetime:
        return self._moment


class FakeIdGenerator:
    def __init__(self) -> None:
        self._counter = 0

    def generate(self) -> UUID:
        self._counter += 1
        return UUID(int=self._counter)


def _valid_input() -> CreateAccountInput:
    return CreateAccountInput(
        account_name="Sitio Boa Vista",
        owner_email="  Maria@Farm.com ",
        owner_name="Maria",
    )


def _register(data: CreateAccountInput):
    return register_account(data, id_generator=FakeIdGenerator(), clock=FakeClock(FIXED_NOW))


def test_register_account_builds_account_owner_and_membership():
    registration = _register(_valid_input())

    assert registration.account.status is AccountStatus.ACTIVE
    assert registration.account.name == "Sitio Boa Vista"

    assert registration.owner.status is UserStatus.PENDING_ACTIVATION
    assert registration.owner.email.value == "maria@farm.com"
    assert registration.owner.idp_subject is None

    assert registration.membership.role is Role.OWNER
    assert registration.membership.status is MembershipStatus.ACTIVE
    assert registration.membership.account_id == registration.account.id
    assert registration.membership.user_id == registration.owner.id


def test_register_account_emits_account_created_event():
    registration = _register(_valid_input())

    assert len(registration.events) == 1
    event = registration.events[0]
    assert isinstance(event, AccountCreated)
    assert event.event_name == "account.created"
    assert event.occurred_at == FIXED_NOW
    assert event.account_id == registration.account.id
    assert event.owner_user_id == registration.owner.id
    assert event.owner_email == "maria@farm.com"


def test_register_account_requires_account_name():
    with pytest.raises(AccountNameRequiredError):
        _register(CreateAccountInput(account_name="  ", owner_email="a@b.com", owner_name="Ana"))


def test_register_account_requires_owner_name():
    with pytest.raises(OwnerNameRequiredError):
        _register(CreateAccountInput(account_name="Farm", owner_email="a@b.com", owner_name=""))


def test_register_account_requires_owner_email():
    with pytest.raises(OwnerEmailRequiredError):
        _register(CreateAccountInput(account_name="Farm", owner_email="  ", owner_name="Ana"))


def test_register_account_rejects_malformed_owner_email():
    with pytest.raises(InvalidEmailError):
        _register(CreateAccountInput(account_name="Farm", owner_email="nope", owner_name="Ana"))
