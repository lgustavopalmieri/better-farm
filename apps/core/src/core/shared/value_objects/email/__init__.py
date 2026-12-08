"""Shared Email value object."""

from core.shared.value_objects.email.email import Email
from core.shared.value_objects.email.errors import InvalidEmailError

__all__ = ["Email", "InvalidEmailError"]
