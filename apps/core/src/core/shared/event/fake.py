"""Test double for the EventPublisher port: records published records in memory."""

from __future__ import annotations

from core.shared.event.handler import EventRecord


class InMemoryEventPublisher:
    def __init__(self) -> None:
        self.published: list[EventRecord] = []

    def publish(self, event: EventRecord) -> None:
        self.published.append(event)
