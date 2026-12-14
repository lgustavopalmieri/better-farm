from __future__ import annotations

from uuid import uuid4

import pytest

from core.modules.account.features.refresh.application.interfaces import AuthenticatingUser
from core.modules.account.features.refresh.application.usecase import RefreshUsecase
from core.modules.account.features.refresh.domain.errors import UserNotActive
from core.modules.account.features.refresh.domain.types import RefreshInput
from core.modules.user.entity import UserStatus
from core.shared.identity import Credentials, InvalidRefreshToken
from core.shared.identity.fake import InMemoryAuthenticator
from core.shared.tests.unit_of_work import FakeUnitOfWork

EMAIL = "maria@farm.com"
PASSWORD = "s3cret-password"
SUBJECT = "idp-subject-1"
USER_ID = uuid4()


class _FakeUserRepository:
    def __init__(self, users: dict[str, AuthenticatingUser]) -> None:
        self._users = users

    def find_by_subject(self, subject: str) -> AuthenticatingUser | None:
        return self._users.get(subject)


class _Context:
    def __init__(self, users: _FakeUserRepository) -> None:
        self.users = users


def _user(*, status: str) -> AuthenticatingUser:
    return AuthenticatingUser(user_id=USER_ID, status=status)


def _authenticator_with_token() -> tuple[InMemoryAuthenticator, str]:
    authenticator = InMemoryAuthenticator()
    authenticator.register(email=EMAIL, password=PASSWORD, subject=SUBJECT)
    session = authenticator.authenticate(Credentials(email=EMAIL, password=PASSWORD))
    return authenticator, session.tokens.refresh_token


def _usecase(
    *, user: AuthenticatingUser | None, authenticator: InMemoryAuthenticator
) -> RefreshUsecase:
    users = {SUBJECT: user} if user is not None else {}
    return RefreshUsecase(
        FakeUnitOfWork(_Context(_FakeUserRepository(users))), authenticator=authenticator
    )


def test_refresh_returns_a_new_session_for_an_active_user() -> None:
    authenticator, refresh_token = _authenticator_with_token()
    usecase = _usecase(user=_user(status=UserStatus.ACTIVE.value), authenticator=authenticator)

    output = usecase.execute(RefreshInput(refresh_token=refresh_token))

    assert output.token_type == "Bearer"
    assert output.access_token
    assert output.refresh_token


def test_refresh_with_an_unknown_token_is_rejected() -> None:
    usecase = _usecase(
        user=_user(status=UserStatus.ACTIVE.value), authenticator=InMemoryAuthenticator()
    )

    with pytest.raises(InvalidRefreshToken):
        usecase.execute(RefreshInput(refresh_token="nope"))


def test_refresh_is_blocked_when_the_user_is_disabled() -> None:
    authenticator, refresh_token = _authenticator_with_token()
    usecase = _usecase(user=_user(status=UserStatus.DISABLED.value), authenticator=authenticator)

    with pytest.raises(UserNotActive):
        usecase.execute(RefreshInput(refresh_token=refresh_token))
