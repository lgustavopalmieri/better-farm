"""The authenticated principal and the token-verification port.

``AuthenticatedIdentity`` is the output of authentication (who the caller is) and the input to
authorization. It is **account-independent**: a user may belong to several accounts with
different roles, so the active account and the role in it are resolved per request (Model B),
never carried here. It crosses protocols, so it carries plain ids — no module types.

``TokenVerifier`` validates a transport credential and produces the identity. The mechanism is
an adapter concern (JWT/JWKS for Cognito; introspection for the in-memory stand-in), so a bad or
expired token raises ``InvalidAccessToken`` in the adapter, never inside a use case.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class AuthenticatedIdentity:
    user_id: str
    subject: str  # the identity-provider ``sub``; used to revoke the caller's sessions on sign-out
    email: str
    name: str


class TokenVerifier(Protocol):
    def verify(self, access_token: str) -> AuthenticatedIdentity: ...
