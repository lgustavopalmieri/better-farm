"""HTTP response mapper for /login: sets the session cookies on success and maps the feature's
errors — plus the shared identity failures it surfaces — to statuses.

The tokens are written to httpOnly cookies here; the response body never carries them.
"""

from __future__ import annotations

from fastapi.responses import JSONResponse

from core.modules.account.features.login.domain.errors import LoginError, UserNotActive
from core.modules.account.features.login.domain.types import LoginOutput
from core.modules.account.features.login.inbound.http.schema import LoginResponse
from core.shared.http import CookiePolicy, fail, ok, set_session_cookies
from core.shared.identity import IdentityError, InvalidCredentials

LoginFailure = LoginError | IdentityError


def success(output: LoginOutput, *, policy: CookiePolicy) -> JSONResponse:
    body = LoginResponse(token_type=output.token_type, expires_in=output.expires_in)
    response = ok(body, status=200)
    set_session_cookies(
        response,
        access_token=output.access_token,
        refresh_token=output.refresh_token,
        access_max_age=output.expires_in,
        policy=policy,
    )
    return response


def map_error(error: LoginFailure) -> JSONResponse:
    if isinstance(error, InvalidCredentials):
        return fail(str(error), status=401)
    if isinstance(error, UserNotActive):
        return fail(str(error), status=403)
    if isinstance(error, IdentityError):
        # A provider fault, not the caller's: hide the detail behind a bad-gateway.
        return fail("identity provider is unavailable", status=502)
    return fail(str(error), status=422)
