"""POST /refresh — exchange the refresh-token cookie for a new session (rotated cookies).

The refresh token is read from its httpOnly cookie, not the body; a missing cookie is a 401.
The thin try/except defers to the feature's response mapper.
"""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from core.modules.account.features.refresh.application.usecase import RefreshUsecase
from core.modules.account.features.refresh.domain.errors import RefreshError
from core.modules.account.features.refresh.domain.types import RefreshInput
from core.modules.account.features.refresh.inbound.http.response_mapper import map_error, success
from core.modules.account.features.refresh.inbound.http.wire import provide_refresh_usecase
from core.shared.http import CookiePolicy, fail, provide_cookie_policy
from core.shared.http.cookies import REFRESH_TOKEN_COOKIE
from core.shared.identity import IdentityError

router = APIRouter(tags=["accounts"])

RefreshUsecaseDep = Annotated[RefreshUsecase, Depends(provide_refresh_usecase)]
CookiePolicyDep = Annotated[CookiePolicy, Depends(provide_cookie_policy)]


@router.post("/refresh", status_code=200)
def refresh(
    request: Request, usecase: RefreshUsecaseDep, policy: CookiePolicyDep
) -> JSONResponse:
    refresh_token = request.cookies.get(REFRESH_TOKEN_COOKIE)
    if refresh_token is None:
        return fail("missing refresh token", status=401)
    try:
        output = usecase.execute(RefreshInput(refresh_token=refresh_token))
    except (RefreshError, IdentityError) as error:
        return map_error(error)
    return success(output, policy=policy)
