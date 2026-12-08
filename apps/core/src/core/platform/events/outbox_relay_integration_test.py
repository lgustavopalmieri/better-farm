from datetime import UTC, datetime
from uuid import uuid4

import pytest
from sqlalchemy import Engine, select

from core.platform.database.postgres.tables import outbox
from core.platform.events.outbox_relay import OutboxRelay
from core.shared.event.handler import EventRecord

pytestmark = pytest.mark.integration

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


class _RecordingDispatcher:
    def __init__(self) -> None:
        self.records: list[EventRecord] = []

    def dispatch(self, event: EventRecord) -> None:
        self.records.append(event)


class _FailingDispatcher:
    def __init__(self) -> None:
        self.calls = 0

    def dispatch(self, event: EventRecord) -> None:
        self.calls += 1
        raise RuntimeError("handler boom")


def _insert_pending(engine: Engine, *, event_name: str = "demo.happened") -> None:
    with engine.begin() as connection:
        connection.execute(
            outbox.insert().values(
                id=uuid4(),
                event_name=event_name,
                occurred_at=NOW,
                payload={"k": "v"},
            )
        )


def _published_at(engine: Engine):
    with engine.connect() as connection:
        return connection.execute(select(outbox.c.published_at)).scalar_one()


def test_run_once_dispatches_pending_events_and_marks_them_published(db: Engine):
    _insert_pending(db, event_name="demo.happened")
    dispatcher = _RecordingDispatcher()

    assert OutboxRelay(db, dispatcher).run_once() == 1
    assert len(dispatcher.records) == 1
    assert dispatcher.records[0].event_name == "demo.happened"
    assert dispatcher.records[0].payload == {"k": "v"}
    assert _published_at(db) is not None


def test_run_once_leaves_the_row_pending_when_the_handler_fails(db: Engine):
    _insert_pending(db)
    dispatcher = _FailingDispatcher()

    # Failure is not published: the row stays pending and is retried next pass (at-least-once).
    assert OutboxRelay(db, dispatcher).run_once() == 0
    assert dispatcher.calls == 1
    assert _published_at(db) is None


def test_run_once_returns_zero_when_there_is_nothing_pending(db: Engine):
    assert OutboxRelay(db, _RecordingDispatcher()).run_once() == 0
