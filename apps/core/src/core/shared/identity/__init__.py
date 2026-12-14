"""Shared identity capability: provisioning, authentication, and token-verification ports."""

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
    InvalidAccessToken,
    InvalidCredentials,
    InvalidRefreshToken,
    MissingAccessToken,
)
from core.shared.identity.provisioning import (
    AccountIdentityProvisioningInput,
    IdentityProvisioner,
    IdentityProvisioningResult,
)
from core.shared.identity.token_verifier import AuthenticatedIdentity, TokenVerifier

__all__ = [
    "AccountIdentityProvisioningInput",
    "AuthTokens",
    "AuthenticatedIdentity",
    "AuthenticatedSession",
    "Authenticator",
    "Credentials",
    "IdentityEmailAlreadyExists",
    "IdentityError",
    "IdentityProvisioner",
    "IdentityProvisioningFailed",
    "IdentityProvisioningResult",
    "InvalidAccessToken",
    "InvalidCredentials",
    "InvalidRefreshToken",
    "MissingAccessToken",
    "TokenVerifier",
]
