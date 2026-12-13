"""OpenFGA Testcontainers fixtures.

``openfga_url`` is session-scoped: it starts one in-memory OpenFGA server and waits for its
health check. ``openfga_provider`` is function-scoped: it provisions a store + model named
uniquely per test (mirroring the admin provisioning step) and builds a data-plane provider
pinned to the resulting ids, so tests never share tuples and exercise the real provisioning.
"""

from __future__ import annotations

import urllib.error
import urllib.request
import uuid
from collections.abc import Iterator
from time import monotonic, sleep

import pytest
from testcontainers.core.container import DockerContainer

from core.platform.authorization.openfga_authorization_provider import (
    OpenFgaAuthorizationProvider,
)
from core.platform.authorization.wire import (
    create_openfga_authorization_provider,
    provision_openfga_authorization,
)

_OPENFGA_IMAGE = "openfga/openfga:v1.10.5"
_HTTP_PORT = 8080
_HEALTH_TIMEOUT_SECONDS = 60.0


def _wait_for_health(api_url: str) -> None:
    deadline = monotonic() + _HEALTH_TIMEOUT_SECONDS
    last_error: Exception | None = None
    while monotonic() < deadline:
        try:
            with urllib.request.urlopen(f"{api_url}/healthz", timeout=2) as response:
                if response.status == 200:
                    return
        except (urllib.error.URLError, ConnectionError, OSError) as error:
            last_error = error
        sleep(0.5)
    raise TimeoutError(f"OpenFGA did not become healthy at {api_url}: {last_error}")


@pytest.fixture(scope="session")
def openfga_url() -> Iterator[str]:
    container = (
        DockerContainer(_OPENFGA_IMAGE)
        .with_command("run")
        .with_env("OPENFGA_DATASTORE_ENGINE", "memory")
        .with_env("OPENFGA_AUTHN_METHOD", "none")
        .with_env("OPENFGA_PLAYGROUND_ENABLED", "false")
        .with_env("OPENFGA_LOG_LEVEL", "error")
        .with_exposed_ports(_HTTP_PORT)
    )
    container.start()
    try:
        host = container.get_container_host_ip()
        port = container.get_exposed_port(_HTTP_PORT)
        api_url = f"http://{host}:{port}"
        _wait_for_health(api_url)
        yield api_url
    finally:
        container.stop()


@pytest.fixture
def openfga_provider(openfga_url: str) -> Iterator[OpenFgaAuthorizationProvider]:
    provisioning = provision_openfga_authorization(
        api_url=openfga_url, store_name=f"better-farm-test-{uuid.uuid4()}"
    )
    provider = create_openfga_authorization_provider(
        api_url=openfga_url, store_id=provisioning.store_id
    )
    try:
        yield provider
    finally:
        provider.close()
