"""Consumer-side event contracts.

``EventRecord`` is what a consumer receives (an outbox row read back: name + time +
JSON payload); ``EventHandler`` reacts to it. The consumer worker routes a record to the
handler registered for its name (ADR-0005).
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
