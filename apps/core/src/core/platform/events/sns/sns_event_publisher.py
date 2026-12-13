"""SNS adapter for the EventPublisher port.

Publishes an outbox event to an SNS topic as a JSON message, with the event name as a
message attribute for consumer-side filtering. The SNS client is injected (built by the
composition root), so this module has no boto3 import and unit tests pass a fake client.
"""

from __future__ import annotations

import json
from typing import Any

from core.shared.event.handler import EventRecord


class SnsEventPublisher:
    def __init__(self, *, topic_arn: str, client: Any) -> None:
        self._topic_arn = topic_arn
        self._client = client

    def publish(self, event: EventRecord) -> None:
        self._client.publish(
            TopicArn=self._topic_arn,
            Message=json.dumps(_to_message(event)),
            MessageAttributes={
                "event_name": {"DataType": "String", "StringValue": event.event_name}
            },
        )


def _to_message(event: EventRecord) -> dict[str, Any]:
    return {
        "event_name": event.event_name,
        "occurred_at": event.occurred_at.isoformat(),
        "payload": event.payload,
    }
