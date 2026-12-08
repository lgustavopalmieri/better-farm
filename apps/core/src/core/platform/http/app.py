"""The HTTP server (FastAPI).

``create_app`` is generic: it holds the engine on ``app.state`` (features read it when wiring
their use cases), registers the app-wide error handlers, and mounts the route registrars it is
given. The registrars live in ``platform/http/routes`` (the composition layer); the entrypoint
passes them in.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable

from fastapi import FastAPI
from sqlalchemy import Engine

from core import __version__
from core.platform.http.errors import register_error_handlers

RouteRegistrar = Callable[[FastAPI], None]


def create_app(engine: Engine, *, routers: Iterable[RouteRegistrar] = ()) -> FastAPI:
    app = FastAPI(
        title="better-farm core",
        version=__version__,
        description="Python FastAPI modular monolith for the AI-heavy bounded contexts.",
    )
    app.state.engine = engine
    register_error_handlers(app)
    for register in routers:
        register(app)
    return app
