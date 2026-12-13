"""Outbox relay process (``python -m core.relay``).

A separate process from the HTTP server: it polls the outbox and publishes each event to
the broker. The broker adapter is injected here (the composition root) — SNS today, a
different adapter later, without changing the relay.
"""

from __future__ import annotations

import logging
import os

import boto3

from core.platform.config import (
    aws_endpoint_url,
    aws_region,
    database_url,
    sns_events_topic_arn,
)
from core.platform.database.postgres.engine import create_db_engine
from core.platform.events.outbox.outbox_relay import OutboxRelay
from core.platform.events.sns.sns_event_publisher import SnsEventPublisher


def main() -> None:
    logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO").upper())
    publisher = SnsEventPublisher(
        topic_arn=sns_events_topic_arn(),
        client=boto3.client("sns", region_name=aws_region(), endpoint_url=aws_endpoint_url()),
    )
    relay = OutboxRelay(create_db_engine(database_url()), publisher)
    logging.getLogger("core.relay").info("relay started — polling the outbox")
    relay.run_forever()


if __name__ == "__main__":
    main()
