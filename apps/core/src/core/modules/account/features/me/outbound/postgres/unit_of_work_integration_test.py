from __future__ import annotations

from datetime import UTC, datetime
from uuid import uuid4

import pytest
from sqlalchemy import Engine

from core.modules.account.features.create.application.usecase import CreateAccountUsecase
from core.modules.account.features.create.outbound.postgres.unit_of_work import (
    SqlAlchemyCreateAccountUnitOfWork,
)
from core.modules.account.features.me.outbound.postgres.unit_of_work import SqlAlchemyMeUnitOfWork
from core.shared.clock.fake import FixedClock
from core.shared.ids.uuid_generator import UuidGenerator
from core.shared.tests.factories.account import create_account_input

pytestmark = pytest.mark.integration

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


def test_list_for_user_returns_the_account_membership(db: Engine):
    output = CreateAccountUsecase(
        SqlAlchemyCreateAccountUnitOfWork(db),
        id_generator=UuidGenerator(),
        clock=FixedClock(NOW),
    ).execute(create_account_input())

    with SqlAlchemyMeUnitOfWork(db) as ctx:
        memberships = ctx.memberships.list_for_user(str(output.owner_user_id))

    assert len(memberships) == 1
    assert memberships[0].account_id == str(output.account_id)
    assert memberships[0].account_name == "Sitio Boa Vista"
    assert memberships[0].role


def test_list_for_user_returns_empty_for_an_unknown_user(db: Engine):
    with SqlAlchemyMeUnitOfWork(db) as ctx:
        assert ctx.memberships.list_for_user(str(uuid4())) == []
