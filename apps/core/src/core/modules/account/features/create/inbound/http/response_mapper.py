"""HTTP response mapper for create-account: builds the success envelope and maps the
feature's domain/outbound errors to the right status.
"""

from __future__ import annotations

from fastapi.responses import JSONResponse

from core.modules.account.features.create.domain.errors import (
    CreateAccountError,
    EmailAlreadyRegistered,
)
from core.modules.account.features.create.domain.types import CreateAccountOutput
from core.modules.account.features.create.inbound.http.schema import CreateAccountResponse
from core.shared.http.response import fail, ok


def success(output: CreateAccountOutput) -> JSONResponse:
    body = CreateAccountResponse(
        account_id=str(output.account_id),
        owner_user_id=str(output.owner_user_id),
        owner_email=output.owner_email,
        account_status=output.account_status,
        owner_status=output.owner_status,
    )
    return ok(body, status=201)


def map_error(error: CreateAccountError) -> JSONResponse:
    if isinstance(error, EmailAlreadyRegistered):
        return fail(str(error), status=409)
    # Remaining create-account validation errors (name/email required, too long, ...).
    return fail(str(error), status=422)
