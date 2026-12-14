"""Test doubles for the identity ports: records provisioning and authentication in memory."""

from __future__ import annotations

from core.shared.identity.authentication import AuthenticatedSession, AuthTokens, Credentials
from core.shared.identity.errors import InvalidCredentials, InvalidRefreshToken
from core.shared.identity.provisioning import (
    AccountIdentityProvisioningInput,
    IdentityProvisioningResult,
)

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
