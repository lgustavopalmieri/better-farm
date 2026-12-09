"""The outbox relay: reads unpublished events and delivers them (ADR-0005).

Runs as a separate worker process — never in the HTTP server, never once-per-pod. For each
pending row it dispatches the event; on success it marks ``published_at``; on failure it
leaves the row pending (retried next pass → at-least-once, so handlers must be idempotent).
"""

from __future__ import annotations

import logging
import time
from collections.abc import Callable, Iterable

from sqlalchemy import Engine, func, select, update

from core.platform.database.postgres.tables import outbox
from core.platform.events.dispatcher import InProcessEventDispatcher
from core.shared.event.handler import EventDispatcher, EventRecord

_logger = logging.getLogger("core.events")

HandlerRegistrar = Callable[[InProcessEventDispatcher, Engine], None]


class OutboxRelay:
    def __init__(self, engine: Engine, dispatcher: EventDispatcher) -> None:
        self._engine = engine
        self._dispatcher = dispatcher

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
                self._dispatcher.dispatch(record)
            except Exception:
                _logger.exception("failed to deliver outbox event %s (%s)", row.id, row.event_name)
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


def create_relay(engine: Engine, *, handlers: Iterable[HandlerRegistrar] = ()) -> OutboxRelay:
    dispatcher = InProcessEventDispatcher()
    for register in handlers:
        register(dispatcher, engine)
    return OutboxRelay(engine, dispatcher)
