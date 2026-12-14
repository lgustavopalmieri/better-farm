"""Authenticator port — exchange credentials for a session and refresh an expired one.

Login and refresh are identity-provider operations (ADR-0003): the provider authenticates and
issues the tokens, and returns the user's stable ``subject``. The provider enforces no business
rule; the features use the subject to read our own database and gate on user status. Cognito is
the production adapter; the in-memory stand-in implements it for now.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Credentials:
    email: str
    password: str


@dataclass(frozen=True)
class AuthTokens:
    access_token: str
    refresh_token: str
    token_type: str
    expires_in: int  # seconds until the access token expires


@dataclass(frozen=True)
class AuthenticatedSession:
    subject: str  # the identity-provider ``sub``; links to our ``users.idp_subject``
    tokens: AuthTokens


class Authenticator(Protocol):
    def authenticate(self, credentials: Credentials) -> AuthenticatedSession: ...

    def refresh(self, refresh_token: str) -> AuthenticatedSession: ...

    def sign_out(self, subject: str) -> None:
        """Revoke every session the subject holds (logout). At-least-once safe: idempotent."""
        ...
