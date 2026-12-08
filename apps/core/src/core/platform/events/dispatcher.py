"""In-process event dispatcher: routes a record to the handlers registered for its name.

This is the first delivery target (no broker yet, ADR-0005). An event may have several
handlers; if one raises, it propagates so the relay leaves the row pending for retry.
"""

from __future__ import annotations

import logging

from core.shared.event.handler import EventHandler, EventRecord

_logger = logging.getLogger("core.events")


class InProcessEventDispatcher:
    def __init__(self) -> None:
        self._handlers: dict[str, list[EventHandler]] = {}

    def register(self, event_name: str, handler: EventHandler) -> None:
        self._handlers.setdefault(event_name, []).append(handler)

    def dispatch(self, event: EventRecord) -> None:
        handlers = self._handlers.get(event.event_name, [])
        if not handlers:
            _logger.warning("no handler registered for event %s", event.event_name)
            return
        for handler in handlers:
            handler.handle(event)
