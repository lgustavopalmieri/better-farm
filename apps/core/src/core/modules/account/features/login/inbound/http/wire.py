"""Dependency wiring for the /login HTTP adapter.

Builds the use case from the engine and the shared Authenticator held on ``app.state`` (the
same in-memory credential store the provisioner writes to). FastAPI resolves this per request.
"""

from __future__ import annotations

from fastapi import Request
from sqlalchemy import Engine

from core.modules.account.features.login.application.usecase import LoginUsecase
from core.modules.account.features.login.outbound.postgres.unit_of_work import (
    SqlAlchemyLoginUnitOfWork,
)
from core.shared.identity import Authenticator


def provide_login_usecase(request: Request) -> LoginUsecase:
    engine: Engine = request.app.state.engine
    authenticator: Authenticator = request.app.state.authenticator
    return LoginUsecase(SqlAlchemyLoginUnitOfWork(engine), authenticator=authenticator)
