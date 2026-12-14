"""Application-layer ports for the /me slice: read the caller's own account memberships.

The read is scoped to the caller's ``user_id`` (their own data), so there is no cross-tenant
exposure; the unit of work exposes only this read.
"""

from __future__ import annotations

from typing import Protocol

from core.modules.account.features.me.domain.types import AccountMembership
from core.shared.unit_of_work import UnitOfWork


class MembershipReadRepository(Protocol):
    def list_for_user(self, user_id: str) -> list[AccountMembership]: ...


class MeContext(Protocol):
    memberships: MembershipReadRepository


MeUnitOfWork = UnitOfWork[MeContext]
