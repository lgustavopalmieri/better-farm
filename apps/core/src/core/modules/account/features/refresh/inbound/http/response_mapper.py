"""HTTP response mapper for /refresh: sets the rotated session cookies on success and maps the
feature's errors — plus the shared identity failures it surfaces — to statuses.
"""

from __future__ import annotations

from fastapi.responses import JSONResponse

from core.modules.account.features.refresh.domain.errors import RefreshError, UserNotActive
from core.modules.account.features.refresh.domain.types import RefreshOutput
from core.modules.account.features.refresh.inbound.http.schema import RefreshResponse
from core.shared.http import CookiePolicy, fail, ok, set_session_cookies
from core.shared.identity import IdentityError, InvalidRefreshToken

RefreshFailure = RefreshError | IdentityError


def success(output: RefreshOutput, *, policy: CookiePolicy) -> JSONResponse:
    body = RefreshResponse(token_type=output.token_type, expires_in=output.expires_in)
    response = ok(body, status=200)
    set_session_cookies(
        response,
        access_token=output.access_token,
        refresh_token=output.refresh_token,
        access_max_age=output.expires_in,
        policy=policy,
    )
    return response


def map_error(error: RefreshFailure) -> JSONResponse:
    if isinstance(error, InvalidRefreshToken):
        return fail(str(error), status=401)
    if isinstance(error, UserNotActive):
        return fail(str(error), status=403)
    if isinstance(error, IdentityError):
        # A provider fault, not the caller's: hide the detail behind a bad-gateway.
        return fail("identity provider is unavailable", status=502)
    return fail(str(error), status=422)
