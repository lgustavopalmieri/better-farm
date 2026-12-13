"""Producer-side event contract: the port the outbox relay publishes through.

The relay reads an outbox row as an ``EventRecord`` and hands it to an ``EventPublisher``.
The concrete adapter (SNS today, a different broker later) lives in platform and is injected
into the relay, so the broker is swappable without touching the relay (ADR-0005).
"""

from __future__ import annotations

from typing import Protocol

from core.shared.event.handler import EventRecord


class EventPublisher(Protocol):
    def publish(self, event: EventRecord) -> None: ...
