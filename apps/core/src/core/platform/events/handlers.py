"""The consumer's handler registry: event name -> the listener that reacts to it.

Mirrors ``http/routes`` — composition lives in platform; features own the listeners.
Listeners that need I/O (database, email) receive the worker's engine. Adding a module's
listener here is what makes its event consumed.
"""

from __future__ import annotations

from sqlalchemy import Engine

from core.modules.account.features.activate.inbound.events.wire import (
    make_account_created_listener,
)
from core.modules.account.features.create.domain.events import ACCOUNT_CREATED
from core.shared.event.handler import EventHandler


def build(engine: Engine) -> dict[str, EventHandler]:
    return {ACCOUNT_CREATED: make_account_created_listener(engine)}
