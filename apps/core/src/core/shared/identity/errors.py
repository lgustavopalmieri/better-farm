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


class InvalidCredentials(IdentityError):
    """The email/password pair was rejected by the identity provider. Maps to 401.

    The message never says whether the email exists, to avoid user enumeration.
    """

    def __init__(self) -> None:
        super().__init__("invalid email or password")


class InvalidRefreshToken(IdentityError):
    """The refresh token is unknown, expired, or revoked. Maps to 401."""

    def __init__(self) -> None:
        super().__init__("invalid or expired refresh token")


class InvalidAccessToken(IdentityError):
    """The access token is missing structure, invalid, or expired. Maps to 401.

    Raised by the token verifier in the adapter when a presented access token cannot be
    turned into an identity — never inside a use case.
    """

    def __init__(self) -> None:
        super().__init__("invalid or expired access token")


class MissingAccessToken(IdentityError):
    """No access token was presented on a request that requires one. Maps to 401."""

    def __init__(self) -> None:
        super().__init__("not authenticated")
