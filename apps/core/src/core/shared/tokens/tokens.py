"""Secret-token port — injectable generation so tests stay deterministic.

Single-use secrets (account activation now, password reset later): a high-entropy value is
emailed to the user and only its hash is stored, so a database leak never yields a usable
token. Hashing is a pure function in ``hashing``; generation is a port because the source
of randomness must be swappable in tests.
"""

from __future__ import annotations

from typing import Protocol


class TokenGenerator(Protocol):
    def generate(self) -> str:
        """A fresh, URL-safe, high-entropy secret."""
        ...
