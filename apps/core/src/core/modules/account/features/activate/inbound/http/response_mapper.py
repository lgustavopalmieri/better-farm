"""HTTP response mapper for activate: builds the success envelope and maps the feature's
domain errors — plus the shared identity/authorization failures it surfaces — to statuses.
"""

from __future__ import annotations

from fastapi.responses import JSONResponse

from core.modules.account.features.activate.domain.errors import (
    ActivateError,
    ActivationEmailMismatch,
    ActivationTokenAlreadyUsed,
    ActivationTokenExpired,
    InvalidActivationToken,
    OwnerAlreadyActive,
    OwnerNotFound,
)
from core.modules.account.features.activate.domain.types import ActivationResult
from core.modules.account.features.activate.inbound.http.schema import ActivateResponse
from core.shared.authorization.errors import AuthorizationError
from core.shared.http.response import fail, ok
from core.shared.identity import IdentityEmailAlreadyExists, IdentityError

ActivateFailure = ActivateError | IdentityError | AuthorizationError


def success(output: ActivationResult) -> JSONResponse:
    body = ActivateResponse(
        account_id=output.account_id,
        user_id=output.user_id,
        email=output.email,
        user_status=output.user_status,
    )
    return ok(body, status=200)


def map_error(error: ActivateFailure) -> JSONResponse:
    if isinstance(error, InvalidActivationToken | ActivationEmailMismatch):
        return fail(str(error), status=400)
    if isinstance(error, ActivationTokenExpired):
        return fail(str(error), status=410)
    if isinstance(error, ActivationTokenAlreadyUsed | OwnerAlreadyActive):
        return fail(str(error), status=409)
    if isinstance(error, OwnerNotFound):
        return fail(str(error), status=404)
    if isinstance(error, IdentityEmailAlreadyExists):
        return fail(str(error), status=409)
    if isinstance(error, IdentityError):
        # A provider fault, not the caller's: hide the detail behind a bad-gateway.
        return fail("identity provider is unavailable", status=502)
    if isinstance(error, AuthorizationError):
        return fail("authorization service is unavailable", status=502)
    # Remaining activate business-rule errors.
    return fail(str(error), status=422)
