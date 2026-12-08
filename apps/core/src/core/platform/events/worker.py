"""Outbox relay worker (``python -m core.platform.events.worker``).

A separate process from the HTTP server: it polls the outbox and delivers events, running
as its own deployable (ECS task / k8s Deployment), decoupled from request handling.
"""

from __future__ import annotations

import logging
import os

from core.platform.config import database_url
from core.platform.database.postgres.engine import create_db_engine
from core.platform.events import handlers
from core.platform.events.outbox_relay import create_relay


def main() -> None:
    logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO").upper())
    relay = create_relay(create_db_engine(database_url()), handlers=[handlers.register])
    relay.run_forever()


if __name__ == "__main__":
    main()
