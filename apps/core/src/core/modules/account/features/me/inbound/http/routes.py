"""GET /me — the authenticated caller's profile and the accounts they belong to.

Private: ``require_identity`` turns the access cookie into the identity (401 if absent or
invalid). The use case reads the caller's own memberships; no cross-tenant exposure.
"""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from core.modules.account.features.me.application.usecase import MeUsecase
from core.modules.account.features.me.domain.types import MeInput
from core.modules.account.features.me.inbound.http.response_mapper import success
from core.modules.account.features.me.inbound.http.wire import provide_me_usecase
from core.shared.http import require_identity
from core.shared.identity import AuthenticatedIdentity

router = APIRouter(tags=["accounts"])

MeUsecaseDep = Annotated[MeUsecase, Depends(provide_me_usecase)]
CurrentIdentityDep = Annotated[AuthenticatedIdentity, Depends(require_identity)]


@router.get("/me", status_code=200)
def me(identity: CurrentIdentityDep, usecase: MeUsecaseDep) -> JSONResponse:
    return success(usecase.execute(MeInput(), identity))
