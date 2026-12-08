from fastapi.testclient import TestClient
from sqlalchemy import create_engine

from core.platform.http.app import create_app
from core.platform.http.routes import health


def test_health_returns_ok():
    # A throwaway engine satisfies create_app; the health route never touches the DB.
    client = TestClient(create_app(create_engine("sqlite://"), routers=[health.register]))

    response = client.get("/health")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["service"] == "core"
    assert "version" in body
