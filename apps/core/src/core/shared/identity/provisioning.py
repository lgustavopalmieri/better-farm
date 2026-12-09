"""IdentityProvisioner port — create and remove identity-provider credentials.

The password lives only in the identity provider (Cognito in production, an in-memory
adapter for now), never in our database. Activation provisions the owner's credential and
binds the returned ``subject`` to the user. The adapter lives in ``platform/identity``.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class AccountIdentityProvisioningInput:
    account_id: str
    user_id: str
    name: str
    email: str
    password: str


@dataclass(frozen=True)
class IdentityProvisioningResult:
    subject: str


class IdentityProvisioner(Protocol):
    def provision_account_identity(
        self, data: AccountIdentityProvisioningInput
    ) -> IdentityProvisioningResult: ...

    def delete_account_identity(self, account_id: str, user_id: str) -> None: ...
