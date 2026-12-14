"""In-memory identity provider — the current stand-in for Cognito (no SDK yet).

Holds credentials in a process-level store: while the HTTP process is up the account exists;
when it restarts, identities are gone (acceptable for the stand-in). The same process serves
activation (provisioning) and login/refresh (authentication), so they share this store; the
relay worker never touches it. Swapping in real Cognito replaces this adapter only.
"""

from __future__ import annotations

import secrets
from dataclasses import dataclass
from uuid import uuid4

from core.shared.identity.authentication import AuthenticatedSession, AuthTokens, Credentials
from core.shared.identity.errors import (
    IdentityEmailAlreadyExists,
    InvalidCredentials,
    InvalidRefreshToken,
)
from core.shared.identity.provisioning import (
    AccountIdentityProvisioningInput,
    IdentityProvisioningResult,
)

_ACCESS_TOKEN_TTL_SECONDS = 3600


@dataclass
class IdentityCredential:
    subject: str
    account_id: str
    user_id: str
    email: str
    name: str
    password: str


# Process-level stores: live for the lifetime of the server process (dev stand-in).
_CREDENTIALS: dict[str, IdentityCredential] = {}
_REFRESH_SESSIONS: dict[str, str] = {}  # refresh_token -> subject


class InMemoryIdentityProvisioner:
    def __init__(self, store: dict[str, IdentityCredential] | None = None) -> None:
        self._store = _CREDENTIALS if store is None else store

    def provision_account_identity(
        self, data: AccountIdentityProvisioningInput
    ) -> IdentityProvisioningResult:
        key = data.email.lower()
        if key in self._store:
            raise IdentityEmailAlreadyExists(data.email)
        subject = str(uuid4())
        self._store[key] = IdentityCredential(
            subject=subject,
            account_id=data.account_id,
            user_id=data.user_id,
            email=data.email,
            name=data.name,
            password=data.password,
        )
        return IdentityProvisioningResult(subject=subject)

    def delete_account_identity(self, account_id: str, user_id: str) -> None:
        for key, credential in list(self._store.items()):
            if credential.account_id == account_id and credential.user_id == user_id:
                del self._store[key]


class InMemoryAuthenticator:
    """Authenticates against the credentials the provisioner stored (same process store) and
    mints opaque stand-in tokens. Real Cognito replaces this with its token endpoints.
    """

    def __init__(
        self,
        store: dict[str, IdentityCredential] | None = None,
        sessions: dict[str, str] | None = None,
    ) -> None:
        self._store = _CREDENTIALS if store is None else store
        self._sessions = _REFRESH_SESSIONS if sessions is None else sessions

    def authenticate(self, credentials: Credentials) -> AuthenticatedSession:
        credential = self._store.get(credentials.email.lower())
        if credential is None or credential.password != credentials.password:
            raise InvalidCredentials()
        return self._issue(credential.subject)

    def refresh(self, refresh_token: str) -> AuthenticatedSession:
        subject = self._sessions.get(refresh_token)
        if subject is None:
            raise InvalidRefreshToken()
        return self._issue(subject)

    def _issue(self, subject: str) -> AuthenticatedSession:
        refresh_token = secrets.token_urlsafe(32)
        self._sessions[refresh_token] = subject
        tokens = AuthTokens(
            access_token=secrets.token_urlsafe(32),
            refresh_token=refresh_token,
            token_type="Bearer",
            expires_in=_ACCESS_TOKEN_TTL_SECONDS,
        )
        return AuthenticatedSession(subject=subject, tokens=tokens)
