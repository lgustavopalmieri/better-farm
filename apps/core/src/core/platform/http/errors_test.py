from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine

from core.platform.http.app import create_app


def _boom_module(app: FastAPI) -> None:
    @app.get("/boom")
    def boom() -> None:
        raise RuntimeError("kaboom")


def _app() -> FastAPI:
    return create_app(create_engine("sqlite://"), modules=[_boom_module])


def test_unexpected_lower_level_error_is_enveloped_as_500():
    # raise_server_exceptions=False lets the registered handler produce the response
    # (otherwise the test client re-raises for visibility).
    client = TestClient(_app(), raise_server_exceptions=False)

    response = client.get("/boom")

    assert response.status_code == 500
    assert response.json() == {"error": True, "errorMessage": "internal server error"}


def test_unknown_route_is_enveloped_as_404():
    response = TestClient(_app()).get("/nope")

    assert response.status_code == 404
    assert response.json()["error"] is True
    assert "errorMessage" in response.json()
