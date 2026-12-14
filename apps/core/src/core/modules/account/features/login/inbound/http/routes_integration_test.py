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
)
from core.shared.clock.fake import FixedClock
from core.shared.http import CookiePolicy
from core.shared.identity.provisioning import AccountIdentityProvisioningInput
from core.shared.ids.uuid_generator import UuidGenerator
from core.shared.tests.factories.account import create_account_input

pytestmark = pytest.mark.integration

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)
PASSWORD = "s3cret-password"
# Insecure so the TestClient (http) keeps and resends the cookies.
_DEV_COOKIES = CookiePolicy(secure=False, samesite="lax", domain=None, refresh_max_age=3600)


def _seed_active_user(
    engine: Engine,
    store: dict[str, IdentityCredential],
    *,
    status: str = UserStatus.ACTIVE.value,
) -> str:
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
            .values(status=status, idp_subject=result.subject)
        )
    return output.owner_email


def _client(engine: Engine, store: dict[str, IdentityCredential]) -> TestClient:
    app = create_app(
        engine,
        routers=[account_routes.register],
        authenticator=InMemoryAuthenticator(store, {}),
        cookie_policy=_DEV_COOKIES,
    )
    return TestClient(app)


def test_login_sets_httponly_cookies_and_keeps_tokens_out_of_the_body(db: Engine):
    store: dict[str, IdentityCredential] = {}
    email = _seed_active_user(db, store)
    client = _client(db, store)

    response = client.post("/login", json={"email": email, "password": PASSWORD})

    assert response.status_code == 200
    body = response.json()
    assert body["error"] is False
    assert body["data"] == {"token_type": "Bearer", "expires_in": 3600}

    set_cookies = "; ".join(response.headers.get_list("set-cookie")).lower()
    assert "access_token=" in set_cookies
    assert "refresh_token=" in set_cookies
    assert "httponly" in set_cookies
    assert client.cookies.get("access_token")


def test_login_with_a_wrong_password_returns_401(db: Engine):
    store: dict[str, IdentityCredential] = {}
    email = _seed_active_user(db, store)

    response = _client(db, store).post("/login", json={"email": email, "password": "wrong"})

    assert response.status_code == 401
    assert response.json()["error"] is True


def test_login_for_a_disabled_user_returns_403(db: Engine):
    store: dict[str, IdentityCredential] = {}
    email = _seed_active_user(db, store, status=UserStatus.DISABLED.value)

    response = _client(db, store).post("/login", json={"email": email, "password": PASSWORD})

    assert response.status_code == 403


def test_login_with_a_malformed_email_returns_422(db: Engine):
    store: dict[str, IdentityCredential] = {}
    response = _client(db, store).post(
        "/login", json={"email": "not-an-email", "password": PASSWORD}
    )
    assert response.status_code == 422
