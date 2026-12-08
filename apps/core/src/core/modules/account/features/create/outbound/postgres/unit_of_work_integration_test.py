from datetime import UTC, datetime

import pytest
from sqlalchemy import Engine, func, select

from core.modules.account.features.create.application.usecase import CreateAccountUsecase
from core.modules.account.features.create.domain.errors import EmailAlreadyRegistered
from core.modules.account.features.create.outbound.postgres.unit_of_work import (
    SqlAlchemyCreateAccountUnitOfWork,
)
from core.platform.database.postgres.tables import accounts, memberships, outbox, users
from core.shared.clock.fake import FixedClock
from core.shared.ids.fake import SequentialIdGenerator
from core.shared.tests.factories.account import create_account_input, user

pytestmark = pytest.mark.integration

FIXED_NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


def _usecase(engine: Engine) -> CreateAccountUsecase:
    return CreateAccountUsecase(
        SqlAlchemyCreateAccountUnitOfWork(engine),
        id_generator=SequentialIdGenerator(),
        clock=FixedClock(FIXED_NOW),
    )


def _count(engine: Engine, table: object) -> int:
    with engine.connect() as connection:
        return connection.execute(select(func.count()).select_from(table)).scalar_one()


def test_create_account_persists_the_graph_and_the_outbox_event(db: Engine):
    output = _usecase(db).execute(create_account_input())

    assert _count(db, accounts) == 1
    assert _count(db, users) == 1
    assert _count(db, memberships) == 1
    assert _count(db, outbox) == 1

    with db.connect() as connection:
        account_row = connection.execute(select(accounts)).one()
        assert account_row.name == "Sitio Boa Vista"
        assert account_row.status == "active"

        user_row = connection.execute(select(users)).one()
        assert user_row.email == "maria@farm.com"
        assert user_row.status == "pending_activation"

        membership_row = connection.execute(select(memberships)).one()
        assert membership_row.role == "owner"
        assert membership_row.account_id == account_row.id
        assert membership_row.user_id == user_row.id

        event_row = connection.execute(select(outbox)).one()
        assert event_row.event_name == "account.created"
        assert event_row.payload["owner_email"] == "maria@farm.com"
        assert event_row.published_at is None

    assert output.owner_email == "maria@farm.com"


def test_database_unique_index_is_the_guard_even_without_the_pre_check(db: Engine):
    # Insert the first user directly (no email_exists pre-check), then a second with the same
    # email: the DB unique index fires and the repository translates it to the clean error.
    with SqlAlchemyCreateAccountUnitOfWork(db) as ctx:
        ctx.users.add(user())

    with pytest.raises(EmailAlreadyRegistered):
        with SqlAlchemyCreateAccountUnitOfWork(db) as ctx:
            ctx.users.add(user())

    assert _count(db, users) == 1


def test_duplicate_email_is_rejected_and_the_transaction_rolls_back(db: Engine):
    _usecase(db).execute(create_account_input())

    with pytest.raises(EmailAlreadyRegistered):
        _usecase(db).execute(create_account_input(account_name="Outro Sitio"))

    assert _count(db, accounts) == 1
    assert _count(db, users) == 1
    assert _count(db, memberships) == 1
    assert _count(db, outbox) == 1
