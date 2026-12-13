from __future__ import annotations

from datetime import UTC, datetime
from uuid import uuid4

import pytest
from sqlalchemy import Engine, select

from core.platform.database.postgres.tables import outbox
from core.platform.events.outbox.outbox_relay import OutboxRelay
from core.shared.event.fake import InMemoryEventPublisher
from core.shared.event.handler import EventRecord

pytestmark = pytest.mark.integration

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


class _FailingPublisher:
    def __init__(self) -> None:
        self.calls = 0

    def publish(self, event: EventRecord) -> None:
        self.calls += 1
        raise RuntimeError("broker boom")


def _insert_pending(engine: Engine, *, event_name: str = "demo.happened") -> None:
    with engine.begin() as connection:
        connection.execute(
            outbox.insert().values(
                id=uuid4(), event_name=event_name, occurred_at=NOW, payload={"k": "v"}
            )
        )


def _published_at(engine: Engine):
    with engine.connect() as connection:
        return connection.execute(select(outbox.c.published_at)).scalar_one()


def test_run_once_publishes_pending_events_and_marks_them_published(db: Engine):
    _insert_pending(db, event_name="demo.happened")
    publisher = InMemoryEventPublisher()

    assert OutboxRelay(db, publisher).run_once() == 1
    assert len(publisher.published) == 1
    assert publisher.published[0].event_name == "demo.happened"
    assert publisher.published[0].payload == {"k": "v"}
    assert _published_at(db) is not None


def test_run_once_leaves_the_row_pending_when_publishing_fails(db: Engine):
    _insert_pending(db)
    publisher = _FailingPublisher()

    assert OutboxRelay(db, publisher).run_once() == 0
    assert publisher.calls == 1
    assert _published_at(db) is None


def test_run_once_returns_zero_when_there_is_nothing_pending(db: Engine):
    assert OutboxRelay(db, InMemoryEventPublisher()).run_once() == 0
