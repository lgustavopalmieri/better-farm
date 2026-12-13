"""The outbox relay: reads unpublished events and publishes them to the broker (ADR-0005).

Runs as a separate worker process — never in the HTTP server, never once-per-pod. For each
pending row it publishes the event through the injected ``EventPublisher`` (SNS today, a
different broker later — the relay never knows which); on success it marks ``published_at``;
on failure it leaves the row pending (retried next pass -> at-least-once, so consumers must
be idempotent).
"""

from __future__ import annotations

import logging
import time

from sqlalchemy import Engine, func, select, update

from core.platform.database.postgres.tables import outbox
from core.shared.event.handler import EventRecord
from core.shared.event.publisher import EventPublisher

_logger = logging.getLogger("core.events")


class OutboxRelay:
    def __init__(self, engine: Engine, publisher: EventPublisher) -> None:
        self._engine = engine
        self._publisher = publisher

    def run_once(self, *, batch_size: int = 100) -> int:
        with self._engine.connect() as connection:
            pending = connection.execute(
                select(outbox.c.id, outbox.c.event_name, outbox.c.occurred_at, outbox.c.payload)
                .where(outbox.c.published_at.is_(None))
                .order_by(outbox.c.created_at)
                .limit(batch_size)
            ).all()

        published = 0
        for row in pending:
            record = EventRecord(
                event_name=row.event_name,
                occurred_at=row.occurred_at,
                payload=row.payload,
            )
            try:
                self._publisher.publish(record)
            except Exception:
                _logger.exception("failed to publish outbox event %s (%s)", row.id, row.event_name)
                continue
            with self._engine.begin() as connection:
                connection.execute(
                    update(outbox).where(outbox.c.id == row.id).values(published_at=func.now())
                )
            published += 1
        return published

    def run_forever(self, *, interval_seconds: float = 2.0) -> None:
        while True:
            self.run_once()
            time.sleep(interval_seconds)
