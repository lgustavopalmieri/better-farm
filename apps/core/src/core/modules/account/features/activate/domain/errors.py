"""Granular domain errors for the activate (set-password) feature.

Each names one violation. The inbound schema aggregates shape errors into a 422; these are
the business-rule failures the use case raises, mapped to transport codes by the feature's
response mapper.
"""

from __future__ import annotations

from core.shared.errors import DomainError


class ActivateError(DomainError):
    pass


class InvalidActivationToken(ActivateError):
    """No activation token matches the presented secret. Maps to 400."""

    def __init__(self) -> None:
        super().__init__("invalid activation token")


class ActivationTokenExpired(ActivateError):
    """The token matched but is past its expiry. Maps to 410."""

    def __init__(self) -> None:
        super().__init__("activation token has expired")


class ActivationTokenAlreadyUsed(ActivateError):
    """The token matched but was already consumed. Maps to 409."""

    def __init__(self) -> None:
        super().__init__("activation token has already been used")


class ActivationEmailMismatch(ActivateError):
    """The confirmation email does not match the token's user. Maps to 400.

    The token authorizes; the email is a confirmation. We never trust the form's email to
    select the account, so a mismatch is rejected without revealing the real address.
    """

    def __init__(self) -> None:
        super().__init__("the email does not match this activation")


class OwnerAlreadyActive(ActivateError):
    """The user bound to the token is already active. Maps to 409."""

    def __init__(self) -> None:
        super().__init__("this account has already been activated")


class OwnerNotFound(ActivateError):
    """The token references a user that no longer exists. Maps to 404."""

    def __init__(self) -> None:
        super().__init__("the account to activate was not found")
