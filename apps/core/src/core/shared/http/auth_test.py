from __future__ import annotations

from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

from core.platform.http.errors import register_error_handlers
from core.shared.http.auth import require_identity
from core.shared.http.cookies import ACCESS_TOKEN_COOKIE
from core.shared.identity.fake import InMemoryTokenVerifier
from core.shared.identity.token_verifier import AuthenticatedIdentity

_IdentityDep = Annotated[AuthenticatedIdentity, Depends(require_identity)]


def _client(verifier: InMemoryTokenVerifier) -> TestClient:
    app = FastAPI()
    register_error_handlers(app)
    app.state.token_verifier = verifier

    @app.get("/_probe")
    def _probe(identity: _IdentityDep) -> dict[str, str]:
        return {"user_id": identity.user_id}

    return TestClient(app)


def _identity() -> AuthenticatedIdentity:
    return AuthenticatedIdentity(user_id="u1", subject="s1", email="e@farm.test", name="N")


def test_valid_access_cookie_yields_the_identity() -> None:
    verifier = InMemoryTokenVerifier()
    verifier.register("good-token", _identity())

    response = _client(verifier).get(
        "/_probe", headers={"Cookie": f"{ACCESS_TOKEN_COOKIE}=good-token"}
    )

    assert response.status_code == 200
    assert response.json() == {"user_id": "u1"}


def test_missing_access_cookie_is_rejected_with_401() -> None:
    response = _client(InMemoryTokenVerifier()).get("/_probe")
    assert response.status_code == 401
    assert response.json()["error"] is True


def test_invalid_access_cookie_is_rejected_with_401() -> None:
    response = _client(InMemoryTokenVerifier()).get(
        "/_probe", headers={"Cookie": f"{ACCESS_TOKEN_COOKIE}=bad-token"}
    )
    assert response.status_code == 401