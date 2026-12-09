"""Route registration for the account module: mounts its features' routers.

Lives in platform (the composition layer) and imports the feature's router; the feature
owns the actual path operations (``inbound/http/routes.py``).
"""

from __future__ import annotations

from fastapi import FastAPI

from core.modules.account.features.activate.inbound.http.routes import router as activate_router
from core.modules.account.features.create.inbound.http.routes import router as create_account_router


def register(app: FastAPI) -> None:
    app.include_router(create_account_router)
    app.include_router(activate_router)
