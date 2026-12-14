"""Request/response schema for /login.

Pydantic validates shape (→ 422). The password is only checked for presence here: the
identity provider is the system of record, and an existing password must not be rejected by a
policy it predates. On success the tokens go into httpOnly cookies, so the response body
carries only non-secret session metadata.
"""

from __future__ import annotations

from pydantic import BaseModel, Field, field_validator

from core.shared.value_objects.email import Email, InvalidEmailError


class LoginRequest(BaseModel):
    email: str = Field(max_length=254)
    password: str = Field(min_length=1, max_length=128)

    @field_validator("email")
    @classmethod
    def _email_is_valid(cls, value: str) -> str:
        try:
            Email.parse(value)
        except InvalidEmailError as error:
            raise ValueError(str(error)) from error
        return value


class LoginResponse(BaseModel):
    token_type: str
    expires_in: int
