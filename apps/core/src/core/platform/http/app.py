"""The HTTP server (FastAPI).

``create_app`` is generic: it holds the engine and the shared adapters (authorization,
identity) on ``app.state`` for features to read when wiring their use cases, registers the
app-wide error handlers, and mounts the route registrars it is given. The authorization
provider is pinned to its provisioned store/model ids (provisioning is an admin step, not a
pod concern) and is closed on shutdown via the lifespan. The registrars live in
``platform/http/routes``; the entrypoint passes them in.
"""

from __future__ import annotations

from collections.abc import AsyncIterator, Callable, Iterable
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import Engine

from core import __version__
from core.platform.http.errors import register_error_handlers

RouteRegistrar = Callable[[FastAPI], None]


@asynccontextmanager
async def _lifespan(app: FastAPI) -> AsyncIterator[None]:
    provider = app.state.authorization_provider
    try:
        yield
    finally:
        if provider is not None and hasattr(provider, "close"):
            provider.close()


def create_app(
    engine: Engine,
    *,
    routers: Iterable[RouteRegistrar] = (),
    authorization_provider: object | None = None,
    identity_provisioner: object | None = None,
    authenticator: object | None = None,
    token_verifier: object | None = None,
    cookie_policy: object | None = None,
) -> FastAPI:
    app = FastAPI(
        title="better-farm core",
        version=__version__,
        description="Python FastAPI modular monolith for the AI-heavy bounded contexts.",
        lifespan=_lifespan,
    )
    app.state.engine = engine
    app.state.authorization_provider = authorization_provider
    app.state.identity_provisioner = identity_provisioner
    app.state.authenticator = authenticator
    app.state.token_verifier = token_verifier
    app.state.cookie_policy = cookie_policy
    register_error_handlers(app)
    for register in routers:
        register(app)
    return app
