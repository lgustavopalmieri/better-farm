"""Consumer-side event contracts.

``EventRecord`` is what a consumer receives (an outbox row read back: name + time +
JSON payload). ``EventHandler`` reacts to it. ``EventDispatcher`` routes a record to its
handlers — in-process now, a broker adapter later (ADR-0005).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any, Protocol


@dataclass(frozen=True)
class EventRecord:
    event_name: str
    occurred_at: datetime
    payload: dict[str, Any]


class EventHandler(Protocol):
    def handle(self, event: EventRecord) -> None: ...


class EventDispatcher(Protocol):
    def dispatch(self, event: EventRecord) -> None: ...
