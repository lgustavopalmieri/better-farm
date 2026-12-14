"""/me use case: return the caller's profile and the accounts they belong to.

A private self-action — it extends ``AuthenticatedUsecase`` (requires an authenticated caller,
no resource authorization) and reads the caller's **own** memberships, so there is no
cross-tenant exposure. Profile fields come from the identity; the memberships come from our DB.
"""

from __future__ import annotations

from core.modules.account.features.me.application.interfaces import MeUnitOfWork
from core.modules.account.features.me.domain.types import MeInput, MeView
from core.shared.identity import AuthenticatedIdentity
from core.shared.usecase import AuthenticatedUsecase


class MeUsecase(AuthenticatedUsecase[MeInput, MeView]):
    def __init__(self, unit_of_work: MeUnitOfWork) -> None:
        self._unit_of_work = unit_of_work

    def _handle(self, data: MeInput, identity: AuthenticatedIdentity) -> MeView:
        with self._unit_of_work as ctx:
            memberships = ctx.memberships.list_for_user(identity.user_id)
        return MeView(
            user_id=identity.user_id,
            email=identity.email,
            name=identity.name,
            memberships=tuple(memberships),
        )
