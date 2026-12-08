"""The HTTP server (FastAPI).

``create_app`` is the composition root: it holds the engine on ``app.state`` (features read
it when wiring their use cases) and registers each module, which in turn mounts its features'
routers. Taking ``engine`` and ``modules`` as arguments keeps it testable.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable

from fastapi import FastAPI
from sqlalchemy import Engine

from core import __version__
from core.platform.http.errors import register_error_handlers
from core.platform.http.health import router as health_router

ModuleRegistrar = Callable[[FastAPI], None]


def create_app(engine: Engine, *, modules: Iterable[ModuleRegistrar] = ()) -> FastAPI:
    app = FastAPI(
        title="better-farm core",
        version=__version__,
        description="Python FastAPI modular monolith for the AI-heavy bounded contexts.",
    )
    app.state.engine = engine
    register_error_handlers(app)
    app.include_router(health_router)
    for register in modules:
        register(app)
    return app
