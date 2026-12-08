"""Test double for the IdGenerator port: deterministic sequential UUIDs."""

from __future__ import annotations

from uuid import UUID


class SequentialIdGenerator:
    def __init__(self) -> None:
        self._counter = 0

    def generate(self) -> UUID:
        self._counter += 1
        return UUID(int=self._counter)
