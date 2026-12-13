"""SQS consumer for domain events (boto3).

Polls the events queue (long-poll), routes each message to the handler registered for its
event name, and deletes it on success. A handler failure leaves the message on the queue:
SQS redelivers it and, after the redrive policy's maxReceiveCount, moves it to the DLQ
(at-least-once, so handlers are idempotent). Runs in a separate worker process. The SQS
client and the handler registry are injected, so a different broker is a new adapter.
"""

from __future__ import annotations

import json
import logging
from datetime import datetime
from typing import Any

from core.shared.event.handler import EventHandler, EventRecord

_logger = logging.getLogger("core.events")


class SqsEventConsumer:
    def __init__(
        self,
        *,
        queue_url: str,
        client: Any,
        handlers: dict[str, EventHandler],
        max_messages: int = 10,
        wait_time_seconds: int = 20,
    ) -> None:
        self._queue_url = queue_url
        self._client = client
        self._handlers = handlers
        self._max_messages = max_messages
        self._wait_time_seconds = wait_time_seconds

    def run_once(self) -> int:
        response = self._client.receive_message(
            QueueUrl=self._queue_url,
            MaxNumberOfMessages=self._max_messages,
            WaitTimeSeconds=self._wait_time_seconds,
            MessageAttributeNames=["All"],
        )
        handled = 0
        for message in response.get("Messages", []):
            if self._process(message):
                handled += 1
        return handled

    def run_forever(self) -> None:
        while True:
            self.run_once()

    def _process(self, message: dict[str, Any]) -> bool:
        record = _parse(message["Body"])
        if record is None:
            _logger.error("discarding unparseable SQS message %s", message.get("MessageId"))
            self._delete(message)
            return False
        handler = self._handlers.get(record.event_name)
        if handler is None:
            _logger.warning("no handler for event %s; discarding", record.event_name)
            self._delete(message)
            return False
        try:
            handler.handle(record)
        except Exception:
            _logger.exception("handler failed for %s; leaving on queue", record.event_name)
            return False
        self._delete(message)
        return True

    def _delete(self, message: dict[str, Any]) -> None:
        self._client.delete_message(
            QueueUrl=self._queue_url, ReceiptHandle=message["ReceiptHandle"]
        )


def _parse(body: str) -> EventRecord | None:
    try:
        data = json.loads(body)
        if data.get("Type") == "Notification" and "Message" in data:
            data = json.loads(data["Message"])
        return EventRecord(
            event_name=data["event_name"],
            occurred_at=datetime.fromisoformat(data["occurred_at"]),
            payload=data["payload"],
        )
    except (json.JSONDecodeError, KeyError, ValueError, TypeError):
        return None
