"""Dependency wiring for the /refresh HTTP adapter.

Builds the use case from the engine and the shared Authenticator held on ``app.state``.
FastAPI resolves this per request.
"""

from __future__ import annotations

from fastapi import Request
from sqlalchemy import Engine

from core.modules.account.features.refresh.application.usecase import RefreshUsecase
from core.modules.account.features.refresh.outbound.postgres.unit_of_work import (
    SqlAlchemyRefreshUnitOfWork,
)
from core.shared.identity import Authenticator


def provide_refresh_usecase(request: Request) -> RefreshUsecase:
    engine: Engine = request.app.state.engine
    authenticator: Authenticator = request.app.state.authenticator
    return RefreshUsecase(SqlAlchemyRefreshUnitOfWork(engine), authenticator=authenticator)
