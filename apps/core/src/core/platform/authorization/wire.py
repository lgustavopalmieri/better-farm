"""Composition for the OpenFGA authorization adapter."""

from __future__ import annotations

from openfga_sdk import ClientConfiguration
from openfga_sdk.sync import OpenFgaClient

from core.platform.authorization.openfga_authorization_provider import (
    OpenFgaAuthorizationProvider,
)


def create_openfga_authorization_provider(
    *, api_url: str, store_name: str
) -> OpenFgaAuthorizationProvider:
    client = OpenFgaClient(ClientConfiguration(api_url=api_url))
    return OpenFgaAuthorizationProvider(client, store_name=store_name)
