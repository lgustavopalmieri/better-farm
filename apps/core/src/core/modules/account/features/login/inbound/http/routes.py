"""POST /login — exchange email and password for a session, delivered as httpOnly cookies.

The thin try/except defers to the feature's response mapper, which sets the cookies and maps
failures to statuses (bad credentials → 401, non-active user → 403, provider fault → 502).
"""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from core.modules.account.features.login.application.usecase import LoginUsecase
from core.modules.account.features.login.domain.errors import LoginError
from core.modules.account.features.login.domain.types import LoginInput
from core.modules.account.features.login.inbound.http.response_mapper import map_error, success
from core.modules.account.features.login.inbound.http.schema import LoginRequest
from core.modules.account.features.login.inbound.http.wire import provide_login_usecase
from core.shared.http import CookiePolicy, provide_cookie_policy
from core.shared.identity import IdentityError

router = APIRouter(tags=["accounts"])

LoginUsecaseDep = Annotated[LoginUsecase, Depends(provide_login_usecase)]
CookiePolicyDep = Annotated[CookiePolicy, Depends(provide_cookie_policy)]


@router.post("/login", status_code=200)
def login(body: LoginRequest, usecase: LoginUsecaseDep, policy: CookiePolicyDep) -> JSONResponse:
    try:
        output = usecase.execute(LoginInput(email=body.email, password=body.password))
    except (LoginError, IdentityError) as error:
        return map_error(error)
    return success(output, policy=policy)
