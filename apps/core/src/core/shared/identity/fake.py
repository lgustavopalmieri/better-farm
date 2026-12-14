"""Test doubles for the identity ports: provisioning, authentication, token verification."""

from __future__ import annotations

from core.shared.identity.authentication import AuthenticatedSession, AuthTokens, Credentials
from core.shared.identity.errors import (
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


class InMemoryIdentityProvisioner:
    def __init__(self) -> None:
        self.provisioned: list[AccountIdentityProvisioningInput] = []
        self.deleted: list[tuple[str, str]] = []
        self._counter = 0

    def provision_account_identity(
        self, data: AccountIdentityProvisioningInput
    ) -> IdentityProvisioningResult:
        self.provisioned.append(data)
        self._counter += 1
        return IdentityProvisioningResult(subject=f"subject-{self._counter}")

    def delete_account_identity(self, account_id: str, user_id: str) -> None:
        self.deleted.append((account_id, user_id))


class InMemoryAuthenticator:
    """Seedable test double for the Authenticator port: register a credential (with its
    subject), then authenticate or refresh against it. Tokens are deterministic strings.
    """

    def __init__(self) -> None:
        self._credentials: dict[str, tuple[str, str]] = {}  # email -> (password, subject)
        self._refresh_tokens: dict[str, str] = {}  # refresh_token -> subject
        self._counter = 0

    def register(self, *, email: str, password: str, subject: str) -> None:
        self._credentials[email.lower()] = (password, subject)

    def authenticate(self, credentials: Credentials) -> AuthenticatedSession:
        record = self._credentials.get(credentials.email.lower())
        if record is None or record[0] != credentials.password:
            raise InvalidCredentials()
        return self._issue(record[1])

    def refresh(self, refresh_token: str) -> AuthenticatedSession:
        subject = self._refresh_tokens.get(refresh_token)
        if subject is None:
            raise InvalidRefreshToken()
        return self._issue(subject)

    def sign_out(self, subject: str) -> None:
        for token in [t for t, s in self._refresh_tokens.items() if s == subject]:
            del self._refresh_tokens[token]

    def _issue(self, subject: str) -> AuthenticatedSession:
        self._counter += 1
        refresh_token = f"refresh-{self._counter}"
        self._refresh_tokens[refresh_token] = subject
        tokens = AuthTokens(
            access_token=f"access-{self._counter}",
            refresh_token=refresh_token,
            token_type="Bearer",
            expires_in=_ACCESS_TOKEN_TTL_SECONDS,
        )
        return AuthenticatedSession(subject=subject, tokens=tokens)


class InMemoryTokenVerifier:
    """Seedable test double for the TokenVerifier port: map an access token to its identity."""

    def __init__(self) -> None:
        self._identities: dict[str, AuthenticatedIdentity] = {}

    def register(self, access_token: str, identity: AuthenticatedIdentity) -> None:
        self._identities[access_token] = identity

    def verify(self, access_token: str) -> AuthenticatedIdentity:
        identity = self._identities.get(access_token)
        if identity is None:
            raise InvalidAccessToken()
        return identity
