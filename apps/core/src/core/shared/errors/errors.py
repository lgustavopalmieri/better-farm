"""Base error type shared across the domain."""

from __future__ import annotations


class DomainError(Exception):
    """Root of every domain error. Infrastructure maps subclasses to transport codes."""
