from __future__ import annotations

import json
from datetime import UTC, datetime

import pytest

from core.platform.events.sqs.sqs_event_consumer import SqsEventConsumer
from core.shared.event.handler import EventRecord
from core.shared.tests.testcontainers.localstack import BrokerConfig, make_client

pytestmark = pytest.mark.integration


class _Recorder:
    def __init__(self) -> None:
        self.received: list[EventRecord] = []

    def handle(self, event: EventRecord) -> None:
        self.received.append(event)


def _send(broker: BrokerConfig, event_name: str = "account.created") -> None:
    make_client("sqs", broker).send_message(
        QueueUrl=broker.queue_url,
        MessageBody=json.dumps(
            {
                "event_name": event_name,
                "occurred_at": datetime(2026, 1, 1, tzinfo=UTC).isoformat(),
                "payload": {"owner_email": "o@example.com"},
            }
        ),
    )


def test_consumer_routes_the_message_to_its_handler_and_removes_it(broker: BrokerConfig):
    _send(broker)
    recorder = _Recorder()
    consumer = SqsEventConsumer(
        queue_url=broker.queue_url,
        client=make_client("sqs", broker),
        handlers={"account.created": recorder},
        wait_time_seconds=5,
    )

    assert consumer.run_once() == 1
    assert recorder.received[0].event_name == "account.created"
    assert consumer.run_once() == 0
