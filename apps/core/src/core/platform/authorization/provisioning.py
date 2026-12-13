"""Provision the OpenFGA store + authorization model (admin, run once per environment).

Not part of the data-plane adapter: this mirrors running migrations — resolve-or-create the
store and publish the model — and returns the store_id (pin as OPENFGA_STORE_ID per
environment) and model_id (informational; pods use the store's latest model). Kept off the
data plane so pods never create/write a model on boot
(ADR-0004); N pods must not race to provision, exactly like migrations (ADR-0008).
"""

from __future__ import annotations

from dataclasses import dataclass

from openfga_sdk import CreateStoreRequest
from openfga_sdk.exceptions import OpenApiException
from openfga_sdk.sync import OpenFgaClient

from core.platform.authorization.authorization_model import build_authorization_model
from core.shared.authorization.errors import AuthorizationError


@dataclass(frozen=True)
class OpenFgaProvisioning:
    store_id: str
    model_id: str


def provision_authorization(client: OpenFgaClient, *, store_name: str) -> OpenFgaProvisioning:
    try:
        store_id = _resolve_store_id(client, store_name)
        client.set_store_id(store_id)
        model = client.write_authorization_model(build_authorization_model())
    except OpenApiException as error:
        raise AuthorizationError("failed to provision the authorization store/model") from error
    return OpenFgaProvisioning(store_id=store_id, model_id=model.authorization_model_id)


def _resolve_store_id(client: OpenFgaClient, store_name: str) -> str:
    existing = client.list_stores()
    for store in existing.stores or []:
        if store.name == store_name:
            return store.id
    return client.create_store(CreateStoreRequest(name=store_name)).id
