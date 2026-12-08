from datetime import UTC, datetime

import pytest

from core.modules.account.entity import Account
from core.modules.account.features.create.application.usecase import CreateAccountUsecase
from core.modules.account.features.create.domain.errors import (
    AccountNameRequiredError,
    EmailAlreadyRegistered,
)
from core.modules.membership.entity import Membership
from core.modules.user.entity import User
from core.shared.clock.fake import FixedClock
from core.shared.ids.fake import SequentialIdGenerator
from core.shared.outbox.fake import InMemoryOutbox
from core.shared.tests.factories.account import create_account_input
from core.shared.tests.unit_of_work import FakeUnitOfWork
from core.shared.value_objects.email import Email

FIXED_NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


class FakeAccountRepository:
    def __init__(self) -> None:
        self.added: list[Account] = []

    def add(self, account: Account) -> None:
        self.added.append(account)


class FakeUserRepository:
    def __init__(self, existing_emails: set[str] | None = None) -> None:
        self._existing = {e.lower() for e in (existing_emails or set())}
        self.added: list[User] = []

    def email_exists(self, email: Email) -> bool:
        return email.value in self._existing

    def add(self, user: User) -> None:
        self.added.append(user)


class FakeMembershipRepository:
    def __init__(self) -> None:
        self.added: list[Membership] = []

    def add(self, membership: Membership) -> None:
        self.added.append(membership)


class FakeContext:
    def __init__(self, users: FakeUserRepository) -> None:
        self.accounts = FakeAccountRepository()
        self.users = users
        self.memberships = FakeMembershipRepository()
        self.outbox = InMemoryOutbox()


def _uow(existing_emails: set[str] | None = None) -> FakeUnitOfWork[FakeContext]:
    return FakeUnitOfWork(FakeContext(FakeUserRepository(existing_emails)))


def _usecase(uow: FakeUnitOfWork[FakeContext]) -> CreateAccountUsecase:
    return CreateAccountUsecase(
        uow,
        id_generator=SequentialIdGenerator(),
        clock=FixedClock(FIXED_NOW),
    )


def test_execute_persists_the_graph_and_enqueues_the_event():
    uow = _uow()

    output = _usecase(uow).execute(create_account_input(owner_email="  Maria@Farm.com "))

    assert uow.committed is True
    assert len(uow.context.accounts.added) == 1
    assert len(uow.context.users.added) == 1
    assert len(uow.context.memberships.added) == 1

    assert len(uow.context.outbox.events) == 1
    assert uow.context.outbox.events[0].event_name == "account.created"

    assert output.owner_email == "maria@farm.com"
    assert output.account_status == "active"
    assert output.owner_status == "pending_activation"


def test_execute_rejects_duplicate_email_and_does_not_commit():
    uow = _uow(existing_emails={"maria@farm.com"})

    with pytest.raises(EmailAlreadyRegistered):
        _usecase(uow).execute(create_account_input())

    assert uow.committed is False
    assert uow.context.accounts.added == []
    assert uow.context.outbox.events == []


def test_execute_rejects_invalid_input_before_opening_a_transaction():
    uow = _uow()

    with pytest.raises(AccountNameRequiredError):
        _usecase(uow).execute(create_account_input(account_name="  "))

    assert uow.entered is False
