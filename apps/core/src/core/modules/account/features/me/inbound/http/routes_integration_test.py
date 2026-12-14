from __future__ import annotations

from datetime import UTC, datetime

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, update

from core.modules.account.features.create.application.usecase import CreateAccountUsecase
from core.modules.account.features.create.outbound.postgres.unit_of_work import (
    SqlAlchemyCreateAccountUnitOfWork,
)
from core.modules.user.entity import UserStatus
from core.platform.database.postgres.tables import users
from core.platform.http.app import create_app
from core.platform.http.routes import account as account_routes
from core.platform.identity.in_memory_identity_provisioner import (
    IdentityCredential,
    InMemoryAuthenticator,
    InMemoryIdentityProvisioner,
    StandInTokenVerifier,
)
from core.shared.clock.fake import FixedClock
from core.shared.http import ACCESS_TOKEN_COOKIE, CookiePolicy
from core.shared.identity.authentication import Credentials
from core.shared.identity.provisioning import AccountIdentityProvisioningInput
from core.shared.ids.uuid_generator import UuidGenerator
from core.shared.tests.factories.account import create_account_input

pytestmark = pytest.mark.integration

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)
PASSWORD = "s3cret-password"
_DEV_COOKIES = CookiePolicy(secure=False, samesite="lax", domain=None, refresh_max_age=3600)


def _harness(engine: Engine) -> tuple[TestClient, str]:
    store: dict[str, IdentityCredential] = {}
    access_sessions: dict[str, str] = {}
    output = CreateAccountUsecase(
        SqlAlchemyCreateAccountUnitOfWork(engine),
        id_generator=UuidGenerator(),
        clock=FixedClock(NOW),
    ).execute(create_account_input())
    result = InMemoryIdentityProvisioner(store).provision_account_identity(
        AccountIdentityProvisioningInput(
            account_id=str(output.account_id),
            user_id=str(output.owner_user_id),
            name="Maria",
            email=output.owner_email,
            password=PASSWORD,
        )
    )
    with engine.begin() as connection:
        connection.execute(
            update(users)
            .where(users.c.id == output.owner_user_id)
            .values(status=UserStatus.ACTIVE.value, idp_subject=result.subject)
        )
    authenticator = InMemoryAuthenticator(store, {}, access_sessions)
    session = authenticator.authenticate(Credentials(email=output.owner_email, password=PASSWORD))
    app = create_app(
        engine,
        routers=[account_routes.register],
        authenticator=authenticator,
        token_verifier=StandInTokenVerifier(engine, access_sessions),
        cookie_policy=_DEV_COOKIES,
    )
    return TestClient(app), session.tokens.access_token


def test_me_returns_the_profile_and_memberships(db: Engine):
    client, access_token = _harness(db)

    response = client.get("/me", headers={"Cookie": f"{ACCESS_TOKEN_COOKIE}={access_token}"})

    assert response.status_code == 200
    data = response.json()["data"]
    assert data["email"] == "maria@farm.com"
    assert data["name"] == "Maria"
    assert len(data["memberships"]) == 1
    membership = data["memberships"][0]
    assert membership["account_name"] == "Sitio Boa Vista"
    assert membership["role"]


def test_me_without_a_cookie_is_401(db: Engine):
    client, _ = _harness(db)
    assert client.get("/me").status_code == 401
