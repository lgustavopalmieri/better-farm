"""Granular domain errors for the create-account feature.

Each names one violation. Shape aggregation (all errors at once) is the inbound schema's
job; the domain fails on the first business-rule violation.
"""

from __future__ import annotations

from core.shared.errors import DomainError


class CreateAccountError(DomainError):
    pass


class AccountNameRequiredError(CreateAccountError):
    def __init__(self) -> None:
        super().__init__("account name is required")


class AccountNameTooLongError(CreateAccountError):
    def __init__(self, max_len: int) -> None:
        super().__init__(f"account name must be at most {max_len} characters")


class OwnerNameRequiredError(CreateAccountError):
    def __init__(self) -> None:
        super().__init__("owner name is required")


class OwnerNameTooLongError(CreateAccountError):
    def __init__(self, max_len: int) -> None:
        super().__init__(f"owner name must be at most {max_len} characters")


class OwnerEmailRequiredError(CreateAccountError):
    def __init__(self) -> None:
        super().__init__("owner email is required")


class EmailAlreadyRegistered(CreateAccountError):
    """Raised by the use case (uniqueness is I/O). Maps to HTTP 409."""

    def __init__(self, email: str) -> None:
        self.email = email
        super().__init__(f"email already registered: {email}")
