"""SQLAlchemy outbox adapter: persists a domain event as a row in the same transaction.

The event's metadata (name, time) goes to columns; its remaining flat fields become a
JSON-safe payload. A relay reads unpublished rows and publishes them to the broker.
"""

from __future__ import annotations

from dataclasses import asdict
from datetime import datetime
from enum import Enum
from uuid import UUID, uuid4

from sqlalchemy import Connection, insert

from core.platform.database.postgres.tables import outbox
from core.shared.event import DomainEvent


class SqlAlchemyOutbox:
    def __init__(self, connection: Connection) -> None:
        self._connection = connection

    def add(self, event: DomainEvent) -> None:
        self._connection.execute(
            insert(outbox).values(
                id=uuid4(),
                event_name=event.event_name,
                occurred_at=event.occurred_at,
                payload=_payload(event),
            )
        )


def _payload(event: DomainEvent) -> dict[str, object]:
    data = asdict(event)
    data.pop("event_name", None)
    data.pop("occurred_at", None)
    return {key: _json_safe(value) for key, value in data.items()}


def _json_safe(value: object) -> object:
    if isinstance(value, UUID):
        return str(value)
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, Enum):
        return value.value
    return value
