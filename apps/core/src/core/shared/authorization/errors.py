"""Errors raised by the policy decision point, mapped by features to transport codes."""

from __future__ import annotations

from core.shared.errors import DomainError


class AuthorizationError(DomainError):
    """Root of policy-decision-point failures."""


class AuthorizationWriteFailed(AuthorizationError):
    def __init__(self) -> None:
        super().__init__("failed to write authorization relationships")


class AuthorizationCheckFailed(AuthorizationError):
    def __init__(self) -> None:
        super().__init__("failed to check authorization")
