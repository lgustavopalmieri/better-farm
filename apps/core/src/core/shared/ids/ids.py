"""IdGenerator port — injectable ids, for deterministic tests."""

from __future__ import annotations

from typing import Protocol
from uuid import UUID


class IdGenerator(Protocol):
    def generate(self) -> UUID: ...
