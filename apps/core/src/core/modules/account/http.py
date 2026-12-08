"""HTTP registration for the account module: mounts the routers of each of its features."""

from __future__ import annotations

from fastapi import FastAPI

from core.modules.account.features.create.inbound.http.routes import router as create_account_router


def register(app: FastAPI) -> None:
    app.include_router(create_account_router)
