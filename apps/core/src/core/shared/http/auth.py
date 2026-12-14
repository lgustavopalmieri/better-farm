"""The authentication dependency for private HTTP routes.

Extracts the access token from its httpOnly cookie and asks the ``TokenVerifier`` held on
``app.state`` to turn it into an ``AuthenticatedIdentity``. A missing cookie or an invalid token
raises (→ 401 via the app-wide handler); the route never sees a token, only the identity. Public
routes simply do not declare this dependency.
"""

from __future__ import annotations

from fastapi import Request

from core.shared.http.cookies import ACCESS_TOKEN_COOKIE
from core.shared.identity import AuthenticatedIdentity, MissingAccessToken, TokenVerifier


def require_identity(request: Request) -> AuthenticatedIdentity:
    verifier: TokenVerifier = request.app.state.token_verifier
    token = request.cookies.get(ACCESS_TOKEN_COOKIE)
    if token is None:
        raise MissingAccessToken()
    return verifier.verify(token)
