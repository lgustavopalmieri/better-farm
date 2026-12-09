"""Dependency wiring for the /activate HTTP adapter.

Builds the use case from the app's engine and the shared adapters held on ``app.state``:
the OpenFGA authorization provider (a startup-initialized singleton) and the in-memory
identity provisioner. FastAPI resolves this per request.
"""

from __future__ import annotations

from fastapi import Request
from sqlalchemy import Engine

from core.modules.account.features.activate.application.usecase import ActivateOwnerUsecase
from core.modules.account.features.activate.outbound.postgres.unit_of_work import (
    SqlAlchemyActivateOwnerUnitOfWork,
)
from core.platform.identity.wire import create_identity_provisioner
from core.shared.authorization import AuthorizationProvider
from core.shared.clock.system import SystemClock
from core.shared.identity import IdentityProvisioner


def provide_activate_owner_usecase(request: Request) -> ActivateOwnerUsecase:
    engine: Engine = request.app.state.engine
    authorization: AuthorizationProvider = request.app.state.authorization_provider
    identity: IdentityProvisioner = (
        getattr(request.app.state, "identity_provisioner", None) or create_identity_provisioner()
    )
    return ActivateOwnerUsecase(
        SqlAlchemyActivateOwnerUnitOfWork(engine),
        identity_provisioner=identity,
        authorization_provider=authorization,
        clock=SystemClock(),
    )
