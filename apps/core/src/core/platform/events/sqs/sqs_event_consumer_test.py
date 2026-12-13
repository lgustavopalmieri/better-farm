from __future__ import annotations

import json
from datetime import UTC, datetime
from typing import Any

from core.platform.events.sqs.sqs_event_consumer import SqsEventConsumer
from core.shared.event.handler import EventRecord

QUEUE = "http://localhost:4566/queue/us-east-1/000000000000/better-farm-events"


def _message(event_name: str = "account.created", *, receipt: str = "r1") -> dict[str, Any]:
    body = json.dumps(
        {
            "event_name": event_name,
            "occurred_at": datetime(2026, 1, 1, tzinfo=UTC).isoformat(),
            "payload": {"owner_email": "o@example.com"},
        }
    )
    return {"Body": body, "ReceiptHandle": receipt, "MessageId": "m1"}


class _FakeSqsClient:
    def __init__(self, messages: list[dict[str, Any]]) -> None:
        self._messages = messages
        self.deleted: list[str] = []

    def receive_message(self, **_: Any) -> dict[str, Any]:
        batch, self._messages = self._messages, []
        return {"Messages": batch}

    def delete_message(self, *, QueueUrl: str, ReceiptHandle: str) -> None:
        self.deleted.append(ReceiptHandle)


class _RecordingHandler:
    def __init__(self) -> None:
        self.received: list[EventRecord] = []

    def handle(self, event: EventRecord) -> None:
        self.received.append(event)


class _FailingHandler:
    def handle(self, event: EventRecord) -> None:
        raise RuntimeError("handler boom")


def _consumer(client: Any, handlers: dict[str, Any]) -> SqsEventConsumer:
    return SqsEventConsumer(queue_url=QUEUE, client=client, handlers=handlers, wait_time_seconds=0)


def test_routes_to_the_handler_and_deletes_the_message_on_success() -> None:
    client = _FakeSqsClient([_message()])
    handler = _RecordingHandler()

    assert _consumer(client, {"account.created": handler}).run_once() == 1
    assert len(handler.received) == 1
    assert handler.received[0].event_name == "account.created"
    assert client.deleted == ["r1"]


def test_leaves_the_message_on_the_queue_when_the_handler_fails() -> None:
    client = _FakeSqsClient([_message(receipt="r9")])

    assert _consumer(client, {"account.created": _FailingHandler()}).run_once() == 0
    assert client.deleted == []


def test_discards_an_event_without_a_registered_handler() -> None:
    client = _FakeSqsClient([_message("unknown.event")])

    assert _consumer(client, {}).run_once() == 0
    assert client.deleted == ["r1"]
