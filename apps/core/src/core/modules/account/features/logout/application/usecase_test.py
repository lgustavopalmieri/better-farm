from __future__ import annotations

import pytest

from core.modules.account.features.logout.application.usecase import LogoutUsecase
from core.modules.account.features.logout.domain.types import LogoutInput
from core.shared.identity import AuthenticatedIdentity, Credentials, InvalidRefreshToken
from core.shared.identity.fake import InMemoryAuthenticator

EMAIL = "maria@farm.com"
PASSWORD = "s3cret-password"
SUBJECT = "idp-subject-1"


def _identity() -> AuthenticatedIdentity:
    return AuthenticatedIdentity(user_id="u1", subject=SUBJECT, email=EMAIL, name="Maria")


def test_logout_revokes_the_callers_sessions() -> None:
    authenticator = InMemoryAuthenticator()
    authenticator.register(email=EMAIL, password=PASSWORD, subject=SUBJECT)
    session = authenticator.authenticate(Credentials(email=EMAIL, password=PASSWORD))

    LogoutUsecase(authenticator).execute(LogoutInput(), _identity())

    with pytest.raises(InvalidRefreshToken):
        authenticator.refresh(session.tokens.refresh_token)
