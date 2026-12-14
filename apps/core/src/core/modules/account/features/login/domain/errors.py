"""Granular domain errors for the login feature.

The identity provider only authenticates; a credential failure surfaces as the shared
``InvalidCredentials``. The rule that a non-active (e.g. disabled) user may not sign in is
ours, enforced by the use case against our database.
"""

from __future__ import annotations

from core.shared.errors import DomainError


class LoginError(DomainError):
    pass


class UserNotActive(LoginError):
    """Credentials were valid but the user is not active in our records. Maps to 403."""

    def __init__(self) -> None:
        super().__init__("this account is not active")
