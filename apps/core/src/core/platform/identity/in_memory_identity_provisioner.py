"""In-memory identity provider — the current stand-in for Cognito (no SDK yet).

Holds credentials in a process-level store: while the HTTP process is up the account
exists; when it restarts, identities are gone (acceptable before login exists). The same
process serves activation, and later login and refresh, so they share this store; the relay
worker never touches it. Swapping in real Cognito replaces this adapter only.
"""

from __future__ import annotations

from dataclasses import dataclass
from uuid import uuid4

from core.shared.identity.errors import IdentityEmailAlreadyExists
from core.shared.identity.provisioning import (
    AccountIdentityProvisioningInput,
    IdentityProvisioningResult,
)


@dataclass
class IdentityCredential:
    subject: str
    account_id: str
    user_id: str
    email: str
    name: str
    password: str


# Process-level store: lives for the lifetime of the server process (dev stand-in).
_CREDENTIALS: dict[str, IdentityCredential] = {}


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
