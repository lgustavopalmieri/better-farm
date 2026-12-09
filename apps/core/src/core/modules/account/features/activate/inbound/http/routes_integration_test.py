from __future__ import annotations

from datetime import UTC, datetime
from uuid import UUID

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, select

from core.modules.account.features.activate.domain.tokens import issue_activation_token
from core.modules.account.features.activate.outbound.postgres.token_issuer import (
    SqlAlchemyActivationTokenIssuer,
)
from core.modules.account.features.create.application.usecase import CreateAccountUsecase
from core.modules.account.features.create.outbound.postgres.unit_of_work import (
    SqlAlchemyCreateAccountUnitOfWork,
)
from core.modules.user.entity import UserId
from core.platform.database.postgres.tables import activation_tokens, users
from core.platform.http.app import create_app
from core.platform.http.routes import account as account_routes
from core.shared.authorization import (
    ACCOUNT_RELATION_OWNER,
    AuthorizationTuple,
    account_ref,
    user_ref,
)
from core.shared.authorization.fake import InMemoryAuthorizationProvider
from core.shared.clock.fake import FixedClock
from core.shared.clock.system import SystemClock
from core.shared.identity.fake import InMemoryIdentityProvisioner
from core.shared.ids.uuid_generator import UuidGenerator
from core.shared.tests.factories.account import create_account_input
from core.shared.tokens.secrets_generator import SecretTokenGenerator

pytestmark = pytest.mark.integration

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


class _Harness:
    def __init__(self, client: TestClient, authorization: InMemoryAuthorizationProvider,
                 identity: InMemoryIdentityProvisioner) -> None:
        self.client = client
        self.authorization = authorization
        self.identity = identity


def _harness(engine: Engine) -> _Harness:
    authorization = InMemoryAuthorizationProvider()
    identity = InMemoryIdentityProvisioner()
    app = create_app(
        engine,
        routers=[account_routes.register],
        authorization_provider=authorization,
        identity_provisioner=identity,
    )
    return _Harness(TestClient(app), authorization, identity)


def _seed_pending_owner(engine: Engine) -> tuple[UUID, UUID, str]:
    output = CreateAccountUsecase(
        SqlAlchemyCreateAccountUnitOfWork(engine),
        id_generator=UuidGenerator(),
        clock=FixedClock(NOW),
    ).execute(create_account_input())
    return output.account_id, output.owner_user_id, output.owner_email


def _issue_token(engine: Engine, user_id: UUID) -> str:
    # Issue against the real clock so the token's expiry is in the future when the use case
    # (which uses the system clock) validates it.
    issued = issue_activation_token(
        UserId(user_id),
        id_generator=UuidGenerator(),
        token_generator=SecretTokenGenerator(),
        clock=SystemClock(),
    )
    SqlAlchemyActivationTokenIssuer(engine).issue(issued)
    return issued.raw_token


def test_activate_sets_password_grants_ownership_and_activates_the_user(db: Engine):
    account_id, user_id, owner_email = _seed_pending_owner(db)
    raw_token = _issue_token(db, user_id)
    harness = _harness(db)

    response = harness.client.post(
        "/activate",
        json={
            "token": raw_token,
            "email": owner_email,
            "password": "s3cret-password",
            "password_confirmation": "s3cret-password",
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert body["error"] is False
    assert body["data"]["user_status"] == "active"

    with db.connect() as connection:
        user_row = connection.execute(
            select(users.c.status, users.c.idp_subject).where(users.c.id == user_id)
        ).one()
        assert user_row.status == "active"
        assert user_row.idp_subject is not None
        consumed = connection.execute(
            select(activation_tokens.c.consumed_at).where(activation_tokens.c.user_id == user_id)
        ).scalar_one()
        assert consumed is not None

    owner_tuple = AuthorizationTuple(
        user=user_ref(str(user_id)),
        relation=ACCOUNT_RELATION_OWNER,
        object=account_ref(str(account_id)),
    )
    assert harness.authorization.check(owner_tuple) is True
    assert harness.identity.provisioned[0].email == owner_email


def test_activate_rejects_an_unknown_token_with_400(db: Engine):
    _seed_pending_owner(db)
    response = _harness(db).client.post(
        "/activate",
        json={
            "token": "not-a-real-token",
            "email": "maria@farm.com",
            "password": "s3cret-password",
            "password_confirmation": "s3cret-password",
        },
    )
    assert response.status_code == 400
    assert response.json()["error"] is True


def test_activate_rejects_a_mismatched_email_with_400(db: Engine):
    _, user_id, _ = _seed_pending_owner(db)
    raw_token = _issue_token(db, user_id)
    response = _harness(db).client.post(
        "/activate",
        json={
            "token": raw_token,
            "email": "intruder@evil.com",
            "password": "s3cret-password",
            "password_confirmation": "s3cret-password",
        },
    )
    assert response.status_code == 400


def test_activate_rejects_mismatched_password_confirmation_with_422(db: Engine):
    _, user_id, owner_email = _seed_pending_owner(db)
    raw_token = _issue_token(db, user_id)
    response = _harness(db).client.post(
        "/activate",
        json={
            "token": raw_token,
            "email": owner_email,
            "password": "s3cret-password",
            "password_confirmation": "different-password",
        },
    )
    assert response.status_code == 422
