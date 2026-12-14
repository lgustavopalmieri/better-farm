"""logout use case: revoke the authenticated caller's sessions at the identity provider.

A private self-action: it extends ``AuthenticatedUsecase`` (requires an authenticated caller,
no resource authorization) and revokes by the identity's ``subject``. Clearing the cookies is
the inbound adapter's job, so the use case returns nothing.
"""

from __future__ import annotations

from core.modules.account.features.logout.domain.types import LogoutInput
from core.shared.identity import AuthenticatedIdentity, Authenticator
from core.shared.usecase import AuthenticatedUsecase


class LogoutUsecase(AuthenticatedUsecase[LogoutInput, None]):
    def __init__(self, authenticator: Authenticator) -> None:
        self._authenticator = authenticator

    def _handle(self, data: LogoutInput, identity: AuthenticatedIdentity) -> None:
        self._authenticator.sign_out(identity.subject)
