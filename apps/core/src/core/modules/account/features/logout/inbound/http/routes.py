"""POST /logout — revoke the authenticated caller's sessions and clear the session cookies.

Private: ``require_identity`` turns the access cookie into the identity (401 if absent or
invalid). The use case revokes the subject's sessions; the mapper clears both cookies.
"""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from core.modules.account.features.logout.application.usecase import LogoutUsecase
from core.modules.account.features.logout.domain.types import LogoutInput
from core.modules.account.features.logout.inbound.http.response_mapper import success
from core.modules.account.features.logout.inbound.http.wire import provide_logout_usecase
from core.shared.http import CookiePolicy, provide_cookie_policy, require_identity
from core.shared.identity import AuthenticatedIdentity

router = APIRouter(tags=["accounts"])

LogoutUsecaseDep = Annotated[LogoutUsecase, Depends(provide_logout_usecase)]
CurrentIdentityDep = Annotated[AuthenticatedIdentity, Depends(require_identity)]
CookiePolicyDep = Annotated[CookiePolicy, Depends(provide_cookie_policy)]


@router.post("/logout", status_code=200)
def logout(
    identity: CurrentIdentityDep, usecase: LogoutUsecaseDep, policy: CookiePolicyDep
) -> JSONResponse:
    usecase.execute(LogoutInput(), identity)
    return success(policy=policy)
