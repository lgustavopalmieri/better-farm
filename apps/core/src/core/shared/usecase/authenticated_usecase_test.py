from __future__ import annotations

from dataclasses import dataclass

from core.shared.identity.token_verifier import AuthenticatedIdentity
from core.shared.usecase.authenticated_usecase import AuthenticatedUsecase


@dataclass(frozen=True)
class _Input:
    value: str


class _EchoUsecase(AuthenticatedUsecase[_Input, str]):
    def _handle(self, data: _Input, identity: AuthenticatedIdentity) -> str:
        return f"{identity.user_id}:{data.value}"


def _identity() -> AuthenticatedIdentity:
    return AuthenticatedIdentity(
        user_id="user-1", subject="idp-sub-1", email="a@farm.test", name="A"
    )


def test_execute_forwards_the_input_and_the_identity_to_handle() -> None:
    result = _EchoUsecase().execute(_Input(value="x"), _identity())
    assert result == "user-1:x"
