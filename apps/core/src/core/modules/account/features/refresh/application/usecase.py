"""refresh use case: validate the refresh token against the identity provider, then enforce
our own rule that only an active user may extend a session.

The provider validates the token and returns the subject; the status gate is ours (ADR-0003),
read from our database by that subject. A user disabled since login is therefore blocked at
the next refresh. No external state is persisted here, so a rejected refresh needs no
compensation: the new tokens are simply never returned.
"""

from __future__ import annotations

from core.modules.account.features.refresh.application.interfaces import (
    AuthenticatingUser,
    RefreshUnitOfWork,
)
from core.modules.account.features.refresh.domain.errors import UserNotActive
from core.modules.account.features.refresh.domain.types import RefreshInput, RefreshOutput
from core.modules.user.entity import UserStatus
from core.shared.identity import Authenticator


class RefreshUsecase:
    def __init__(self, unit_of_work: RefreshUnitOfWork, *, authenticator: Authenticator) -> None:
        self._unit_of_work = unit_of_work
        self._authenticator = authenticator

    def execute(self, data: RefreshInput) -> RefreshOutput:
        session = self._authenticator.refresh(data.refresh_token)
        with self._unit_of_work as ctx:
            _ensure_active(ctx.users.find_by_subject(session.subject))
        tokens = session.tokens
        return RefreshOutput(
            access_token=tokens.access_token,
            refresh_token=tokens.refresh_token,
            token_type=tokens.token_type,
            expires_in=tokens.expires_in,
        )


def _ensure_active(user: AuthenticatingUser | None) -> None:
    if user is None or user.status != UserStatus.ACTIVE.value:
        raise UserNotActive()
