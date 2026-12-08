"""Dependency wiring for the HTTP adapter: build the use case from the app's engine,
with the real Clock and IdGenerator. FastAPI resolves this per request.
"""

from __future__ import annotations

from fastapi import Request
from sqlalchemy import Engine

from core.modules.account.features.create.application.usecase import CreateAccountUsecase
from core.modules.account.features.create.outbound.postgres.unit_of_work import (
    SqlAlchemyCreateAccountUnitOfWork,
)
from core.shared.clock.system import SystemClock
from core.shared.ids.uuid_generator import UuidGenerator


def provide_create_account_usecase(request: Request) -> CreateAccountUsecase:
    engine: Engine = request.app.state.engine
    return CreateAccountUsecase(
        SqlAlchemyCreateAccountUnitOfWork(engine),
        id_generator=UuidGenerator(),
        clock=SystemClock(),
    )
