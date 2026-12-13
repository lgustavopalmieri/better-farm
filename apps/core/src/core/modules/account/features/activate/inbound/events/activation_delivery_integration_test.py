from __future__ import annotations

from datetime import UTC, datetime

import pytest
from sqlalchemy import Engine, func, select

from core.modules.account.features.create.application.usecase import CreateAccountUsecase
from core.modules.account.features.create.outbound.postgres.unit_of_work import (
    SqlAlchemyCreateAccountUnitOfWork,
)
from core.platform.database.postgres.tables import activation_tokens
from core.platform.events import handlers as event_handlers
from core.platform.events.outbox.outbox_relay import OutboxRelay
from core.platform.events.sns.sns_event_publisher import SnsEventPublisher
from core.platform.events.sqs.sqs_event_consumer import SqsEventConsumer
from core.shared.clock.fake import FixedClock
from core.shared.ids.fake import SequentialIdGenerator
from core.shared.tests.factories.account import create_account_input
from core.shared.tests.testcontainers.localstack import BrokerConfig, make_client

pytestmark = pytest.mark.integration

FIXED_NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


def test_account_created_flows_through_the_broker_and_issues_an_activation_token(
    db: Engine, broker: BrokerConfig
):
    CreateAccountUsecase(
        SqlAlchemyCreateAccountUnitOfWork(db),
        id_generator=SequentialIdGenerator(),
        clock=FixedClock(FIXED_NOW),
    ).execute(create_account_input())

    relay = OutboxRelay(
        db, SnsEventPublisher(topic_arn=broker.topic_arn, client=make_client("sns", broker))
    )
    assert relay.run_once() == 1

    consumer = SqsEventConsumer(
        queue_url=broker.queue_url,
        client=make_client("sqs", broker),
        handlers=event_handlers.build(db),
        wait_time_seconds=10,
    )
    assert consumer.run_once() == 1

    with db.connect() as connection:
        token_count = connection.execute(
            select(func.count()).select_from(activation_tokens)
        ).scalar_one()
    assert token_count == 1
