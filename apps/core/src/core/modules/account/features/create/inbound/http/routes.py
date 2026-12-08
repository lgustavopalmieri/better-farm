"""POST /accounts — the public bootstrap endpoint that creates an account and its owner."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from core.modules.account.features.create.application.usecase import CreateAccountUsecase
from core.modules.account.features.create.domain.errors import CreateAccountError
from core.modules.account.features.create.domain.types import CreateAccountInput
from core.modules.account.features.create.inbound.http.response_mapper import map_error, success
from core.modules.account.features.create.inbound.http.schema import CreateAccountRequest
from core.modules.account.features.create.inbound.http.wire import provide_create_account_usecase

router = APIRouter(tags=["accounts"])

CreateAccountUsecaseDep = Annotated[CreateAccountUsecase, Depends(provide_create_account_usecase)]


@router.post("/accounts", status_code=201)
def create_account(body: CreateAccountRequest, usecase: CreateAccountUsecaseDep) -> JSONResponse:
    try:
        output = usecase.execute(
            CreateAccountInput(
                account_name=body.account_name,
                owner_email=body.owner_email,
                owner_name=body.owner_name,
            )
        )
    except CreateAccountError as error:
        return map_error(error)
    return success(output)
