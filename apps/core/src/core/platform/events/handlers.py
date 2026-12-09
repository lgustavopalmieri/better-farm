"""The event-handler registry: every module's listeners, registered on the dispatcher.

Mirrors ``http/routes`` — the composition lives in platform; features own the listeners.
Listeners that need I/O (database, email) receive the worker's engine. Adding a module
listener = add its registration here.
"""

from __future__ import annotations

from sqlalchemy import Engine

from core.modules.account.features.activate.inbound.events.wire import (
    make_account_created_listener,
)
from core.modules.account.features.create.domain.events import ACCOUNT_CREATED
from core.platform.events.dispatcher import InProcessEventDispatcher


def register(dispatcher: InProcessEventDispatcher, engine: Engine) -> None:
    dispatcher.register(ACCOUNT_CREATED, make_account_created_listener(engine))
