"""Liveness route (plain payload, not the envelope — it is a probe endpoint)."""

from __future__ import annotations

from fastapi import APIRouter, FastAPI
from pydantic import BaseModel

from core import __version__

_router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str


@_router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", service="core", version=__version__)


def register(app: FastAPI) -> None:
    app.include_router(_router)
