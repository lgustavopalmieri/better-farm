"""The event-handler registry: every module's listeners, registered on the dispatcher.

Mirrors ``http/routes`` — the composition lives in platform; features own the listeners.
Adding a module listener = add its registration here.
"""

from __future__ import annotations

from core.modules.account.features.create.domain.events import ACCOUNT_CREATED
from core.modules.account.features.create.inbound.events.wire import make_account_created_listener
from core.platform.events.dispatcher import InProcessEventDispatcher


def register(dispatcher: InProcessEventDispatcher) -> None:
    dispatcher.register(ACCOUNT_CREATED, make_account_created_listener())
