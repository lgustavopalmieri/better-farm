"""The real IdGenerator: random UUIDv4."""

from __future__ import annotations

from uuid import UUID, uuid4


class UuidGenerator:
    def generate(self) -> UUID:
        return uuid4()
