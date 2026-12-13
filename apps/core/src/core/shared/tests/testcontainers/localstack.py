"""LocalStack Testcontainers fixtures for the event broker (SNS + SQS).

``broker`` starts one ephemeral LocalStack, creates the topic + queue with a raw-delivery
subscription, and yields the endpoint and ARNs so integration tests publish via SNS and
consume via SQS against the real services. The queue is drained per test for isolation.
"""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from collections.abc import Iterator
from dataclasses import dataclass
from time import monotonic, sleep
from typing import Any

import boto3
import pytest
from testcontainers.core.container import DockerContainer

_IMAGE = "localstack/localstack:4.4.0"
_PORT = 4566
_REGION = "us-east-1"
_HEALTH_TIMEOUT_SECONDS = 90.0
_READY = {"available", "running"}


@dataclass(frozen=True)
class BrokerConfig:
    endpoint_url: str
    region: str
    topic_arn: str
    queue_url: str


def make_client(service: str, broker: BrokerConfig) -> Any:
    return _client(service, broker.endpoint_url)


def _client(service: str, endpoint: str) -> Any:
    return boto3.client(
        service,
        region_name=_REGION,
        endpoint_url=endpoint,
        aws_access_key_id="test",
        aws_secret_access_key="test",
    )


def _wait_for_services(endpoint: str) -> None:
    deadline = monotonic() + _HEALTH_TIMEOUT_SECONDS
    last = ""
    while monotonic() < deadline:
        try:
            with urllib.request.urlopen(f"{endpoint}/_localstack/health", timeout=3) as response:
                services = json.loads(response.read()).get("services", {})
                if services.get("sqs") in _READY and services.get("sns") in _READY:
                    return
                last = json.dumps(services)
        except (urllib.error.URLError, OSError) as error:
            last = str(error)
        sleep(0.5)
    raise TimeoutError(f"LocalStack sqs/sns not ready at {endpoint}: {last}")


@pytest.fixture(scope="session")
def _localstack() -> Iterator[BrokerConfig]:
    container = (
        DockerContainer(_IMAGE)
        .with_env("SERVICES", "sqs,sns")
        .with_env("SQS_ENDPOINT_STRATEGY", "path")
        .with_exposed_ports(_PORT)
    )
    container.start()
    try:
        endpoint = f"http://{container.get_container_host_ip()}:{container.get_exposed_port(_PORT)}"
        _wait_for_services(endpoint)
        sqs, sns = _client("sqs", endpoint), _client("sns", endpoint)
        queue_url = sqs.create_queue(QueueName="better-farm-events")["QueueUrl"]
        queue_arn = sqs.get_queue_attributes(
            QueueUrl=queue_url, AttributeNames=["QueueArn"]
        )["Attributes"]["QueueArn"]
        topic_arn = sns.create_topic(Name="better-farm-events")["TopicArn"]
        sns.subscribe(
            TopicArn=topic_arn,
            Protocol="sqs",
            Endpoint=queue_arn,
            Attributes={"RawMessageDelivery": "true"},
        )
        yield BrokerConfig(
            endpoint_url=endpoint, region=_REGION, topic_arn=topic_arn, queue_url=queue_url
        )
    finally:
        container.stop()


@pytest.fixture
def broker(_localstack: BrokerConfig) -> BrokerConfig:
    sqs = _client("sqs", _localstack.endpoint_url)
    while True:
        messages = sqs.receive_message(
            QueueUrl=_localstack.queue_url, MaxNumberOfMessages=10, WaitTimeSeconds=0
        ).get("Messages", [])
        if not messages:
            break
        for message in messages:
            sqs.delete_message(
                QueueUrl=_localstack.queue_url, ReceiptHandle=message["ReceiptHandle"]
            )
    return _localstack
