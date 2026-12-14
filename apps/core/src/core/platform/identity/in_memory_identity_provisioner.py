"""In-memory identity provider — the current stand-in for Cognito (no SDK yet).

Holds credentials and sessions in process-level stores: while the HTTP process is up the
account exists; on restart they are gone (acceptable for the stand-in). The same process serves
activation (provisioning), login/refresh/logout (authentication) and request authentication
(token verification), so they share these stores; the relay worker never touches them. Token
verification introspects the opaque access token to a ``subject`` and resolves the user from our
own database (the identity is account-independent; account/role are per request). Swapping in
real Cognito — which verifies a JWT offline against JWKS and signs out via GlobalSignOut —
replaces this adapter only.
"""

from __future__ import annotations

import secrets
from dataclasses import dataclass
from uuid import uuid4

from sqlalchemy import Engine, select

from core.platform.database.postgres.tables import users
from core.shared.identity.authentication import AuthenticatedSession, AuthTokens, Credentials
from core.shared.identity.errors import (
    IdentityEmailAlreadyExists,
    InvalidAccessToken,
    InvalidCredentials,
    InvalidRefreshToken,
)
from core.shared.identity.provisioning import (
    AccountIdentityProvisioningInput,
    IdentityProvisioningResult,
)
from core.shared.identity.token_verifier import AuthenticatedIdentity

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
_ACCESS_SESSIONS: dict[str, str] = {}  # access_token -> subject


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
    mints opaque stand-in tokens, tracking the refresh and access tokens to their subject.
    ``sign_out`` revokes every session the subject holds. Real Cognito replaces this with its
    token endpoints and GlobalSignOut.
    """

    def __init__(
        self,
        store: dict[str, IdentityCredential] | None = None,
        sessions: dict[str, str] | None = None,
        access_sessions: dict[str, str] | None = None,
    ) -> None:
        self._store = _CREDENTIALS if store is None else store
        self._sessions = _REFRESH_SESSIONS if sessions is None else sessions
        self._access_sessions = _ACCESS_SESSIONS if access_sessions is None else access_sessions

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

    def sign_out(self, subject: str) -> None:
        for token in [t for t, s in self._sessions.items() if s == subject]:
            del self._sessions[token]
        for token in [t for t, s in self._access_sessions.items() if s == subject]:
            del self._access_sessions[token]

    def _issue(self, subject: str) -> AuthenticatedSession:
        access_token = secrets.token_urlsafe(32)
        refresh_token = secrets.token_urlsafe(32)
        self._sessions[refresh_token] = subject
        self._access_sessions[access_token] = subject
        tokens = AuthTokens(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="Bearer",
            expires_in=_ACCESS_TOKEN_TTL_SECONDS,
        )
        return AuthenticatedSession(subject=subject, tokens=tokens)


class StandInTokenVerifier:
    """Verifies an access token by introspecting the process session store to a ``subject``,
    then resolving the user from our database. The identity is account-independent (account and
    role are per request). Real Cognito replaces this with offline JWT/JWKS verification.
    """

    def __init__(self, engine: Engine, access_sessions: dict[str, str] | None = None) -> None:
        self._engine = engine
        self._access_sessions = _ACCESS_SESSIONS if access_sessions is None else access_sessions

    def verify(self, access_token: str) -> AuthenticatedIdentity:
        subject = self._access_sessions.get(access_token)
        if subject is None:
            raise InvalidAccessToken()
        with self._engine.connect() as connection:
            row = connection.execute(
                select(users.c.id, users.c.email, users.c.name).where(
                    users.c.idp_subject == subject
                )
            ).first()
        if row is None:
            raise InvalidAccessToken()
        return AuthenticatedIdentity(
            user_id=str(row.id),
            subject=subject,
            email=row.email,
            name=row.name,
        )
