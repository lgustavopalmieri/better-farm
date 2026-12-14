"""Granular domain errors for the refresh feature.

A bad or expired refresh token surfaces as the shared ``InvalidRefreshToken``. The rule that
a non-active (e.g. disabled) user may no longer refresh a session is ours, enforced by the use
case against our database — so disabling a user revokes their ability to extend a session.
"""

from __future__ import annotations

from core.shared.errors import DomainError


class RefreshError(DomainError):
    pass


class UserNotActive(RefreshError):
    """The refresh token was valid but the user is not active in our records. Maps to 403."""

    def __init__(self) -> None:
        super().__init__("this account is not active")
