"""POST /activate — the set-password step: the emailed token authorizes, the user sets a
password in the identity provider, becomes active, and is granted ownership of the account.
"""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from core.modules.account.features.activate.application.usecase import ActivateOwnerUsecase
from core.modules.account.features.activate.domain.errors import ActivateError
from core.modules.account.features.activate.domain.types import ActivationRequest
from core.modules.account.features.activate.inbound.http.response_mapper import map_error, success
from core.modules.account.features.activate.inbound.http.schema import ActivateRequest
from core.modules.account.features.activate.inbound.http.wire import provide_activate_owner_usecase
from core.shared.authorization.errors import AuthorizationError
from core.shared.identity import IdentityError

router = APIRouter(tags=["accounts"])

ActivateOwnerUsecaseDep = Annotated[
    ActivateOwnerUsecase, Depends(provide_activate_owner_usecase)
]


@router.post("/activate", status_code=200)
def activate_account(body: ActivateRequest, usecase: ActivateOwnerUsecaseDep) -> JSONResponse:
    try:
        output = usecase.execute(
            ActivationRequest(token=body.token, email=body.email, password=body.password)
        )
    except (ActivateError, IdentityError, AuthorizationError) as error:
        return map_error(error)
    return success(output)
