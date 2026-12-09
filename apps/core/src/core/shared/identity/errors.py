"""Errors raised by identity-provider adapters, mapped by features to transport codes."""

from __future__ import annotations

from core.shared.errors import DomainError


class IdentityError(DomainError):
    """Root of identity-provider failures."""


class IdentityEmailAlreadyExists(IdentityError):
    """The identity provider already has a credential for this email. Maps to 409."""

    def __init__(self, email: str) -> None:
        self.email = email
        super().__init__(f"identity already exists for email: {email}")


class IdentityProvisioningFailed(IdentityError):
    """Provisioning the credential failed for a reason the caller cannot fix. Maps to 502."""

    def __init__(self) -> None:
        super().__init__("failed to provision identity")
