from datetime import UTC, datetime

import pytest
from sqlalchemy import Engine, select

from core.modules.account.features.create.application.usecase import CreateAccountUsecase
from core.modules.account.features.create.outbound.postgres.unit_of_work import (
    SqlAlchemyCreateAccountUnitOfWork,
)
from core.platform.database.postgres.tables import outbox
from core.platform.events import handlers as event_handlers
from core.platform.events.outbox_relay import create_relay
from core.shared.clock.fake import FixedClock
from core.shared.ids.fake import SequentialIdGenerator
from core.shared.tests.factories.account import create_account_input

pytestmark = pytest.mark.integration

FIXED_NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


def test_account_created_is_delivered_through_the_module_wiring(db: Engine):
    # Write side: creating the account enqueues account.created in the outbox.
    CreateAccountUsecase(
        SqlAlchemyCreateAccountUnitOfWork(db),
        id_generator=SequentialIdGenerator(),
        clock=FixedClock(FIXED_NOW),
    ).execute(create_account_input())

    # Delivery side: the relay built from the real module registration delivers it.
    relay = create_relay(db, handlers=[event_handlers.register])

    assert relay.run_once() == 1
    with db.connect() as connection:
        assert connection.execute(select(outbox.c.published_at)).scalar_one() is not None
    assert relay.run_once() == 0
