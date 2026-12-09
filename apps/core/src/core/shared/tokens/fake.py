"""Test double for TokenGenerator: deterministic, sequential secrets."""

from __future__ import annotations


class SequentialTokenGenerator:
    def __init__(self, prefix: str = "token") -> None:
        self._prefix = prefix
        self._counter = 0

    def generate(self) -> str:
        self._counter += 1
        return f"{self._prefix}-{self._counter}"
