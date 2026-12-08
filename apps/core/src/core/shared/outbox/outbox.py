"""Transactional-outbox port (ADR-0005).

The use case appends events in the same transaction as the state change, so both commit
atomically; a relay later reads the outbox and publishes them to the broker.
"""

from __future__ import annotations

from typing import Protocol

from core.shared.event import DomainEvent


class EventOutbox(Protocol):
    def add(self, event: DomainEvent) -> None: ...
