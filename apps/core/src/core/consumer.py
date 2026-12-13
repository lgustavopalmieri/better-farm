"""Event consumer process (``python -m core.consumer``).

A separate process from the HTTP server and the relay: it polls the events queue and runs
the registered listeners. The SQS client and the handler registry are injected here (the
composition root).
"""

from __future__ import annotations

import logging
import os

import boto3

from core.platform.config import (
    aws_endpoint_url,
    aws_region,
    database_url,
    sqs_events_queue_url,
)
from core.platform.database.postgres.engine import create_db_engine
from core.platform.events import handlers
from core.platform.events.sqs.sqs_event_consumer import SqsEventConsumer


def main() -> None:
    logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO").upper())
    engine = create_db_engine(database_url())
    consumer = SqsEventConsumer(
        queue_url=sqs_events_queue_url(),
        client=boto3.client("sqs", region_name=aws_region(), endpoint_url=aws_endpoint_url()),
        handlers=handlers.build(engine),
    )
    logging.getLogger("core.consumer").info("consumer started — polling %s", sqs_events_queue_url())
    consumer.run_forever()


if __name__ == "__main__":
    main()
