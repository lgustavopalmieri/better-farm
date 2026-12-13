from __future__ import annotations

import json
from datetime import UTC, datetime
from typing import Any

from core.platform.events.sns.sns_event_publisher import SnsEventPublisher
from core.shared.event.handler import EventRecord

TOPIC = "arn:aws:sns:us-east-1:000000000000:better-farm-events"


class _FakeSnsClient:
    def __init__(self) -> None:
        self.published: list[dict[str, Any]] = []

    def publish(self, **kwargs: Any) -> dict[str, Any]:
        self.published.append(kwargs)
        return {"MessageId": "fake"}


def test_publishes_the_event_as_json_with_the_event_name_attribute() -> None:
    client = _FakeSnsClient()
    publisher = SnsEventPublisher(topic_arn=TOPIC, client=client)

    publisher.publish(
        EventRecord(
            event_name="account.created",
            occurred_at=datetime(2026, 1, 1, 12, 0, tzinfo=UTC),
            payload={"owner_email": "o@example.com"},
        )
    )

    assert len(client.published) == 1
    call = client.published[0]
    assert call["TopicArn"] == TOPIC
    assert call["MessageAttributes"]["event_name"]["StringValue"] == "account.created"
    message = json.loads(call["Message"])
    assert message["event_name"] == "account.created"
    assert message["occurred_at"] == "2026-01-01T12:00:00+00:00"
    assert message["payload"] == {"owner_email": "o@example.com"}
