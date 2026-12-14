from __future__ import annotations

from uuid import uuid4

import pytest

from core.modules.account.features.login.application.interfaces import AuthenticatingUser
from core.modules.account.features.login.application.usecase import LoginUsecase
from core.modules.account.features.login.domain.errors import UserNotActive
from core.modules.account.features.login.domain.types import LoginInput
from core.modules.user.entity import UserStatus
from core.shared.identity import InvalidCredentials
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


def _authenticator() -> InMemoryAuthenticator:
    authenticator = InMemoryAuthenticator()
    authenticator.register(email=EMAIL, password=PASSWORD, subject=SUBJECT)
    return authenticator


def _usecase(
    *, user: AuthenticatingUser | None, authenticator: InMemoryAuthenticator
) -> LoginUsecase:
    users = {SUBJECT: user} if user is not None else {}
    return LoginUsecase(
        FakeUnitOfWork(_Context(_FakeUserRepository(users))), authenticator=authenticator
    )


def test_login_authenticates_then_returns_a_session_for_an_active_user() -> None:
    usecase = _usecase(user=_user(status=UserStatus.ACTIVE.value), authenticator=_authenticator())

    output = usecase.execute(LoginInput(email=EMAIL, password=PASSWORD))

    assert output.token_type == "Bearer"
    assert output.expires_in == 3600
    assert output.access_token
    assert output.refresh_token


def test_login_with_a_wrong_password_is_rejected() -> None:
    usecase = _usecase(user=_user(status=UserStatus.ACTIVE.value), authenticator=_authenticator())

    with pytest.raises(InvalidCredentials):
        usecase.execute(LoginInput(email=EMAIL, password="wrong"))


def test_login_is_blocked_when_the_user_is_disabled() -> None:
    usecase = _usecase(user=_user(status=UserStatus.DISABLED.value), authenticator=_authenticator())

    with pytest.raises(UserNotActive):
        usecase.execute(LoginInput(email=EMAIL, password=PASSWORD))


def test_login_is_blocked_when_no_local_user_matches_the_subject() -> None:
    usecase = _usecase(user=None, authenticator=_authenticator())

    with pytest.raises(UserNotActive):
        usecase.execute(LoginInput(email=EMAIL, password=PASSWORD))
