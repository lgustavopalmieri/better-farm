"""Dependency wiring for the GET /me HTTP adapter."""

from __future__ import annotations

from fastapi import Request
from sqlalchemy import Engine

from core.modules.account.features.me.application.usecase import MeUsecase
from core.modules.account.features.me.outbound.postgres.unit_of_work import SqlAlchemyMeUnitOfWork


def provide_me_usecase(request: Request) -> MeUsecase:
    engine: Engine = request.app.state.engine
    return MeUsecase(SqlAlchemyMeUnitOfWork(engine))
