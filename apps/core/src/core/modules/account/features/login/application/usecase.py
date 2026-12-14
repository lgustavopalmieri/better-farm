"""login use case: authenticate against the identity provider, then enforce our own rule
that only an active user may sign in.

The provider only checks the password (ADR-0003); the status gate is ours, read from our
database by the provider's subject. Order is authenticate-then-check so a wrong password never
reveals whether the account exists. No external state is persisted here, so a rejected login
needs no compensation: the minted tokens are simply never returned.
"""

from __future__ import annotations

from core.modules.account.features.login.application.interfaces import (
    AuthenticatingUser,
    LoginUnitOfWork,
)
from core.modules.account.features.login.domain.errors import UserNotActive
from core.modules.account.features.login.domain.types import LoginInput, LoginOutput
from core.modules.user.entity import UserStatus
from core.shared.identity import Authenticator, Credentials


class LoginUsecase:
    def __init__(self, unit_of_work: LoginUnitOfWork, *, authenticator: Authenticator) -> None:
        self._unit_of_work = unit_of_work
        self._authenticator = authenticator

    def execute(self, data: LoginInput) -> LoginOutput:
        session = self._authenticator.authenticate(
            Credentials(email=data.email, password=data.password)
        )
        with self._unit_of_work as ctx:
            _ensure_active(ctx.users.find_by_subject(session.subject))
        tokens = session.tokens
        return LoginOutput(
            access_token=tokens.access_token,
            refresh_token=tokens.refresh_token,
            token_type=tokens.token_type,
            expires_in=tokens.expires_in,
        )


def _ensure_active(user: AuthenticatingUser | None) -> None:
    if user is None or user.status != UserStatus.ACTIVE.value:
        raise UserNotActive()
