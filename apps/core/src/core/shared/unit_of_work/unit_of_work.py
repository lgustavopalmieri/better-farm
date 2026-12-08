"""Generic unit-of-work port: one transaction as a context manager.

``TContext`` is the set of writes a feature needs inside the transaction (its repositories
+ the outbox); it varies per feature, so each feature supplies its own context type while
reusing this shape. Commit on clean exit, roll back on exception.
"""

from __future__ import annotations

from typing import Protocol, TypeVar

TContext = TypeVar("TContext")


class UnitOfWork(Protocol[TContext]):
    def __enter__(self) -> TContext: ...

    def __exit__(self, exc_type: object, exc: object, tb: object) -> bool | None: ...
