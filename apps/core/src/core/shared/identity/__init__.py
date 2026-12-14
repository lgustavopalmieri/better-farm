"""Shared identity capability: provisioning and authentication ports, inputs, and errors."""

from core.shared.identity.authentication import (
    AuthenticatedSession,
    Authenticator,
    AuthTokens,
    Credentials,
)
from core.shared.identity.errors import (
    IdentityEmailAlreadyExists,
    IdentityError,
    IdentityProvisioningFailed,
    InvalidCredentials,
    InvalidRefreshToken,
)
from core.shared.identity.provisioning import (
    AccountIdentityProvisioningInput,
    IdentityProvisioner,
    IdentityProvisioningResult,
)

__all__ = [
    "AccountIdentityProvisioningInput",
    "AuthTokens",
    "AuthenticatedSession",
    "Authenticator",
    "Credentials",
    "IdentityEmailAlreadyExists",
    "IdentityError",
    "IdentityProvisioner",
    "IdentityProvisioningFailed",
    "IdentityProvisioningResult",
    "InvalidCredentials",
    "InvalidRefreshToken",
]
