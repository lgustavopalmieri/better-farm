"""Application entry point: builds the FastAPI app and wires in the routers."""

from fastapi import FastAPI

from core import __version__
from core.api.health import router as health_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="better-farm core",
        version=__version__,
        description="Python FastAPI modular monolith for the AI-heavy bounded contexts.",
    )
    app.include_router(health_router)
    return app


app = create_app()
