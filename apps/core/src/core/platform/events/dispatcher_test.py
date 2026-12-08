from datetime import UTC, datetime

from core.platform.events.dispatcher import InProcessEventDispatcher
from core.shared.event.handler import EventRecord


class _Recorder:
    def __init__(self) -> None:
        self.received: list[EventRecord] = []

    def handle(self, event: EventRecord) -> None:
        self.received.append(event)


def _record(name: str = "account.created") -> EventRecord:
    return EventRecord(event_name=name, occurred_at=datetime(2026, 1, 1, tzinfo=UTC), payload={})


def test_dispatch_calls_every_handler_registered_for_the_event():
    dispatcher = InProcessEventDispatcher()
    first, second = _Recorder(), _Recorder()
    dispatcher.register("account.created", first)
    dispatcher.register("account.created", second)

    record = _record()
    dispatcher.dispatch(record)

    assert first.received == [record]
    assert second.received == [record]


def test_dispatch_without_a_handler_is_a_noop():
    dispatcher = InProcessEventDispatcher()
    dispatcher.dispatch(_record("unknown.event"))  # must not raise
