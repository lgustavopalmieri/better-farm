"""Test double for IdentityProvisioner: records provisioning in memory."""

from __future__ import annotations

from core.shared.identity.provisioning import (
    AccountIdentityProvisioningInput,
    IdentityProvisioningResult,
)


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
