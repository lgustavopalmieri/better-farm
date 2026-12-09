"""OpenFGA adapter for the AuthorizationProvider port (synchronous client).

Wraps the OpenFGA sync SDK: writes/deletes relationship tuples and answers checks,
translating SDK failures into the shared authorization errors. ``initialize`` resolves (or
creates) the store and publishes the model; call it once at startup, like running
migrations — it is bootstrap, not part of the data-plane port.
"""

from __future__ import annotations

from collections.abc import Sequence

from openfga_sdk import CreateStoreRequest
from openfga_sdk.client.models import ClientCheckRequest, ClientTuple, ClientWriteRequest
from openfga_sdk.exceptions import OpenApiException
from openfga_sdk.sync import OpenFgaClient

from core.platform.authorization.authorization_model import build_authorization_model
from core.shared.authorization.errors import (
    AuthorizationCheckFailed,
    AuthorizationError,
    AuthorizationWriteFailed,
)
from core.shared.authorization.types import AuthorizationTuple


class OpenFgaAuthorizationProvider:
    def __init__(self, client: OpenFgaClient, *, store_name: str) -> None:
        self._client = client
        self._store_name = store_name

    def initialize(self) -> None:
        try:
            self._client.set_store_id(self._resolve_store_id())
            model = self._client.write_authorization_model(build_authorization_model())
            self._client.set_authorization_model_id(model.authorization_model_id)
        except OpenApiException as error:
            raise AuthorizationError(
                "failed to initialize the authorization provider"
            ) from error

    def write_relationships(self, relationships: Sequence[AuthorizationTuple]) -> None:
        if not relationships:
            return
        try:
            self._client.write(
                ClientWriteRequest(writes=[self._to_tuple(r) for r in relationships])
            )
        except OpenApiException as error:
            raise AuthorizationWriteFailed() from error

    def delete_relationships(self, relationships: Sequence[AuthorizationTuple]) -> None:
        if not relationships:
            return
        try:
            self._client.write(
                ClientWriteRequest(deletes=[self._to_tuple(r) for r in relationships])
            )
        except OpenApiException as error:
            raise AuthorizationWriteFailed() from error

    def check(self, relationship: AuthorizationTuple) -> bool:
        try:
            response = self._client.check(
                ClientCheckRequest(
                    user=relationship.user,
                    relation=relationship.relation,
                    object=relationship.object,
                )
            )
        except OpenApiException as error:
            raise AuthorizationCheckFailed() from error
        return bool(response.allowed)

    def batch_check(self, checks: Sequence[AuthorizationTuple]) -> list[bool]:
        if not checks:
            return []
        try:
            responses = self._client.client_batch_check(
                [
                    ClientCheckRequest(user=c.user, relation=c.relation, object=c.object)
                    for c in checks
                ]
            )
        except OpenApiException as error:
            raise AuthorizationCheckFailed() from error
        return [bool(response.allowed) for response in responses]

    def close(self) -> None:
        self._client.close()

    def _resolve_store_id(self) -> str:
        existing = self._client.list_stores()
        for store in existing.stores or []:
            if store.name == self._store_name:
                return store.id
        return self._client.create_store(CreateStoreRequest(name=self._store_name)).id

    @staticmethod
    def _to_tuple(relationship: AuthorizationTuple) -> ClientTuple:
        return ClientTuple(
            user=relationship.user,
            relation=relationship.relation,
            object=relationship.object,
        )
