"""Shared identity-provisioning capability: the port, its inputs, and its errors."""

from core.shared.identity.errors import (
    IdentityEmailAlreadyExists,
    IdentityError,
    IdentityProvisioningFailed,
)
from core.shared.identity.provisioning import (
    AccountIdentityProvisioningInput,
    IdentityProvisioner,
    IdentityProvisioningResult,
)

__all__ = [
    "AccountIdentityProvisioningInput",
    "IdentityEmailAlreadyExists",
    "IdentityError",
    "IdentityProvisioner",
    "IdentityProvisioningFailed",
    "IdentityProvisioningResult",
]
