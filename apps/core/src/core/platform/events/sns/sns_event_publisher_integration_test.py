from __future__ import annotations

import json
from datetime import UTC, datetime

import pytest

from core.platform.events.sns.sns_event_publisher import SnsEventPublisher
from core.shared.event.handler import EventRecord
from core.shared.tests.testcontainers.localstack import BrokerConfig, make_client

pytestmark = pytest.mark.integration


def test_published_event_is_delivered_to_the_subscribed_queue(broker: BrokerConfig):
    publisher = SnsEventPublisher(topic_arn=broker.topic_arn, client=make_client("sns", broker))

    publisher.publish(
        EventRecord(
            event_name="account.created",
            occurred_at=datetime(2026, 1, 1, 12, 0, tzinfo=UTC),
            payload={"owner_email": "o@example.com"},
        )
    )

    response = make_client("sqs", broker).receive_message(
        QueueUrl=broker.queue_url, MaxNumberOfMessages=1, WaitTimeSeconds=10
    )
    bodies = [json.loads(m["Body"]) for m in response.get("Messages", [])]
    assert len(bodies) == 1
    assert bodies[0]["event_name"] == "account.created"
    assert bodies[0]["payload"] == {"owner_email": "o@example.com"}
