"""The application-wide HTTP response envelope and its builders.

Every response has the shape ``{ "error": bool, "data"?: ..., "errorMessage"?: ... }``:
success carries ``data``; failure carries ``errorMessage``. Builders return a ready
``JSONResponse`` with the right status.
"""

from __future__ import annotations

from typing import Any

from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field


class ApiResponse(BaseModel):
    error: bool
    data: Any = None
    error_message: str | None = Field(default=None, serialization_alias="errorMessage")


def _json(body: ApiResponse, status: int) -> JSONResponse:
    content = body.model_dump(by_alias=True, exclude_none=True)
    return JSONResponse(status_code=status, content=content)


def ok(data: Any, *, status: int = 200) -> JSONResponse:
    return _json(ApiResponse(error=False, data=jsonable_encoder(data)), status)


def fail(message: str, *, status: int) -> JSONResponse:
    return _json(ApiResponse(error=True, error_message=message), status)
