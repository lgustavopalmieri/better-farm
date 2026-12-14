"""App-wide error handlers so every error response uses the envelope too.

Feature-specific domain/outbound errors are mapped by each feature's response mapper. These
handlers cover the cross-cutting cases: unauthenticated requests (401), request-shape
validation (422), framework HTTP errors (404/405/...), and anything unexpected (500, logged).
"""

from __future__ import annotations

import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from core.shared.http.response import fail
from core.shared.identity import InvalidAccessToken, MissingAccessToken

_logger = logging.getLogger("core.http")


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(MissingAccessToken)
    @app.exception_handler(InvalidAccessToken)
    async def _on_unauthenticated(_: Request, error: Exception) -> JSONResponse:
        return fail(str(error), status=401)

    @app.exception_handler(RequestValidationError)
    async def _on_validation_error(_: Request, error: RequestValidationError) -> JSONResponse:
        fields = [
            f"{'.'.join(str(part) for part in item['loc'][1:])}: {item['msg']}"
            for item in error.errors()
        ]
        return fail("; ".join(fields) or "invalid request", status=422)

    @app.exception_handler(HTTPException)
    async def _on_http_error(_: Request, error: HTTPException) -> JSONResponse:
        return fail(str(error.detail), status=error.status_code)

    @app.exception_handler(Exception)
    async def _on_unexpected_error(_: Request, error: Exception) -> JSONResponse:
        _logger.exception("unhandled error", exc_info=error)
        return fail("internal server error", status=500)
