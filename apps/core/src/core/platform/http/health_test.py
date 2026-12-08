from fastapi.testclient import TestClient
from sqlalchemy import create_engine

from core.platform.http.app import create_app


def test_health_returns_ok():
    # A throwaway engine satisfies create_app; the health route never touches the DB.
    client = TestClient(create_app(create_engine("sqlite://")))

    response = client.get("/health")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["service"] == "core"
    assert "version" in body
