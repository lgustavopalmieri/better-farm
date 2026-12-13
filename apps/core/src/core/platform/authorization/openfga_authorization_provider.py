"""OpenFGA adapter for the AuthorizationProvider port — data plane only (ADR-0004).

Wraps the OpenFGA sync SDK for write/delete tuples and checks, translating SDK failures into
the shared authorization errors. The store and model are NOT created here: that is
provisioning (``core.provision_openfga``), run once per environment like migrations. The
client is pre-pinned to the store_id and model_id by the composition root, so pods never
create or write a model on boot.
"""

from __future__ import annotations

from collections.abc import Sequence

from openfga_sdk.client.models import ClientCheckRequest, ClientTuple, ClientWriteRequest
from openfga_sdk.exceptions import OpenApiException
from openfga_sdk.sync import OpenFgaClient

from core.shared.authorization.errors import (
    AuthorizationCheckFailed,
    AuthorizationWriteFailed,
)
from core.shared.authorization.types import AuthorizationTuple


class OpenFgaAuthorizationProvider:
    def __init__(self, client: OpenFgaClient) -> None:
        self._client = client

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

    @staticmethod
    def _to_tuple(relationship: AuthorizationTuple) -> ClientTuple:
        return ClientTuple(
            user=relationship.user,
            relation=relationship.relation,
            object=relationship.object,
        )
