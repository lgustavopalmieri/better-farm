"""In-memory PDP for unit tests: stores tuples and derives account permissions.

Mirrors the OpenFGA model only as far as the MVP needs: a direct tuple, plus the account
permissions implied by ``owner``.
"""

from __future__ import annotations

from collections.abc import Sequence

from core.shared.authorization.relations import (
    ACCOUNT_PERMISSIONS,
    ACCOUNT_RELATION_OWNER,
)
from core.shared.authorization.types import AuthorizationTuple


class InMemoryAuthorizationProvider:
    def __init__(self) -> None:
        self._tuples: set[tuple[str, str, str]] = set()

    def write_relationships(self, relationships: Sequence[AuthorizationTuple]) -> None:
        for rel in relationships:
            self._tuples.add((rel.user, rel.relation, rel.object))

    def delete_relationships(self, relationships: Sequence[AuthorizationTuple]) -> None:
        for rel in relationships:
            self._tuples.discard((rel.user, rel.relation, rel.object))

    def check(self, relationship: AuthorizationTuple) -> bool:
        key = (relationship.user, relationship.relation, relationship.object)
        if key in self._tuples:
            return True
        if relationship.relation in ACCOUNT_PERMISSIONS:
            owner = (relationship.user, ACCOUNT_RELATION_OWNER, relationship.object)
            return owner in self._tuples
        return False

    def batch_check(self, checks: Sequence[AuthorizationTuple]) -> list[bool]:
        return [self.check(check) for check in checks]
