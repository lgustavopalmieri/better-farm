"""AuthorizationProvider port — the policy decision point (PDP).

Writes and deletes relationship tuples and answers permission checks. The OpenFGA adapter
lives in ``platform/authorization``; an in-memory fake backs unit tests. Store and model
bootstrap is an adapter concern, kept off this data-plane port.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from core.shared.authorization.types import AuthorizationTuple


class AuthorizationProvider(Protocol):
    def write_relationships(self, relationships: Sequence[AuthorizationTuple]) -> None: ...

    def delete_relationships(self, relationships: Sequence[AuthorizationTuple]) -> None: ...

    def check(self, relationship: AuthorizationTuple) -> bool: ...

    def batch_check(self, checks: Sequence[AuthorizationTuple]) -> list[bool]: ...
