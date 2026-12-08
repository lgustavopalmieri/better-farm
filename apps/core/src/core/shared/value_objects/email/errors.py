"""Errors for the shared Email value object."""

from __future__ import annotations

from core.shared.errors import DomainError


class InvalidEmailError(DomainError):
    """Raised when a string cannot be parsed into a valid :class:`Email`."""
