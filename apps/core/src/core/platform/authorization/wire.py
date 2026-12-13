"""Composition for the OpenFGA authorization adapter (data plane) and its provisioning."""

from __future__ import annotations

from openfga_sdk import ClientConfiguration
from openfga_sdk.sync import OpenFgaClient

from core.platform.authorization.openfga_authorization_provider import (
    OpenFgaAuthorizationProvider,
)
from core.platform.authorization.provisioning import (
    OpenFgaProvisioning,
    provision_authorization,
)


def create_openfga_authorization_provider(
    *, api_url: str, store_id: str
) -> OpenFgaAuthorizationProvider:
    client = OpenFgaClient(ClientConfiguration(api_url=api_url))
    if store_id:
        client.set_store_id(store_id)
    return OpenFgaAuthorizationProvider(client)


def provision_openfga_authorization(*, api_url: str, store_name: str) -> OpenFgaProvisioning:
    client = OpenFgaClient(ClientConfiguration(api_url=api_url))
    try:
        return provision_authorization(client, store_name=store_name)
    finally:
        client.close()
