from __future__ import annotations

from datetime import UTC, datetime
from uuid import UUID

import pytest
from sqlalchemy import Engine, update

from core.modules.account.features.create.application.usecase import CreateAccountUsecase
from core.modules.account.features.create.outbound.postgres.unit_of_work import (
    SqlAlchemyCreateAccountUnitOfWork,
)
from core.modules.account.features.refresh.outbound.postgres.unit_of_work import (
    SqlAlchemyRefreshUnitOfWork,
)
from core.modules.user.entity import UserStatus
from core.platform.database.postgres.tables import users
from core.shared.clock.fake import FixedClock
from core.shared.ids.uuid_generator import UuidGenerator
from core.shared.tests.factories.account import create_account_input

pytestmark = pytest.mark.integration

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)
SUBJECT = "idp-subject-1"


def _seed_active_user(engine: Engine) -> UUID:
    output = CreateAccountUsecase(
        SqlAlchemyCreateAccountUnitOfWork(engine),
        id_generator=UuidGenerator(),
        clock=FixedClock(NOW),
    ).execute(create_account_input())
    with engine.begin() as connection:
        connection.execute(
            update(users)
            .where(users.c.id == output.owner_user_id)
            .values(status=UserStatus.ACTIVE.value, idp_subject=SUBJECT)
        )
    return output.owner_user_id


def test_find_by_subject_returns_the_active_user(db: Engine):
    user_id = _seed_active_user(db)

    with SqlAlchemyRefreshUnitOfWork(db) as ctx:
        user = ctx.users.find_by_subject(SUBJECT)

    assert user is not None
    assert user.user_id == user_id
    assert user.status == UserStatus.ACTIVE.value


def test_find_by_subject_returns_none_when_no_user_matches(db: Engine):
    with SqlAlchemyRefreshUnitOfWork(db) as ctx:
        assert ctx.users.find_by_subject("absent-subject") is None
