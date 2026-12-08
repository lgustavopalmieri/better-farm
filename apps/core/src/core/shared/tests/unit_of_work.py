"""Generic fake unit of work: yields a given context, tracks entry and commit."""

from __future__ import annotations

from typing import Generic, TypeVar

TContext = TypeVar("TContext")


class FakeUnitOfWork(Generic[TContext]):
    def __init__(self, context: TContext) -> None:
        self.context = context
        self.entered = False
        self.committed = False

    def __enter__(self) -> TContext:
        self.entered = True
        return self.context

    def __exit__(self, exc_type: object, exc: object, tb: object) -> bool:
        if exc_type is None:
            self.committed = True
        return False
