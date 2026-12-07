"""Liveness endpoint — a minimal check that the server is up and responding."""

from fastapi import APIRouter
from pydantic import BaseModel

from core import __version__

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", service="core", version=__version__)
