from __future__ import annotations

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, func, select

from core.platform.database.postgres.tables import accounts, memberships, outbox, users
from core.platform.http.app import create_app
from core.platform.http.routes import account as account_routes

pytestmark = pytest.mark.integration


def _client(engine: Engine) -> TestClient:
    return TestClient(create_app(engine, routers=[account_routes.register]))


def _count(engine: Engine, table: object) -> int:
    with engine.connect() as connection:
        return connection.execute(select(func.count()).select_from(table)).scalar_one()


def test_post_accounts_creates_the_graph_and_enqueues_the_event(db: Engine):
    response = _client(db).post(
        "/accounts",
        json={
            "account_name": "Sitio Boa Vista",
            "owner_email": "maria@farm.com",
            "owner_name": "Maria",
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["error"] is False
    data = body["data"]
    assert data["owner_email"] == "maria@farm.com"
    assert data["account_status"] == "active"
    assert data["owner_status"] == "pending_activation"

    assert _count(db, accounts) == 1
    assert _count(db, users) == 1
    assert _count(db, memberships) == 1
    with db.connect() as connection:
        event = connection.execute(select(outbox)).one()
        assert event.event_name == "account.created"


def test_post_accounts_rejects_duplicate_email_with_409(db: Engine):
    client = _client(db)
    base = {"owner_email": "maria@farm.com", "owner_name": "Maria"}

    assert client.post("/accounts", json={**base, "account_name": "First"}).status_code == 201
    duplicate = client.post("/accounts", json={**base, "account_name": "Second"})
    assert duplicate.status_code == 409
    assert duplicate.json()["error"] is True
    assert "errorMessage" in duplicate.json()

    assert _count(db, accounts) == 1


def test_post_accounts_rejects_invalid_body_with_422(db: Engine):
    response = _client(db).post(
        "/accounts",
        json={"account_name": "", "owner_email": "not-an-email", "owner_name": ""},
    )

    assert response.status_code == 422
    assert response.json()["error"] is True
    assert "errorMessage" in response.json()
