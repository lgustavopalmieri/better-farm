"""Test double for the EventOutbox port: records appended events in memory."""

from __future__ import annotations

from core.shared.event import DomainEvent


class InMemoryOutbox:
    def __init__(self) -> None:
        self.events: list[DomainEvent] = []

    def add(self, event: DomainEvent) -> None:
        self.events.append(event)
