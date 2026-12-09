"""Request/response schemas for /activate.

Pydantic validates shape and aggregates field errors into a 422 (the inbound layer's job):
the password policy and the password/confirmation match live here. The token authorizes;
the email is a confirmation the use case matches against the token's user.
"""

from __future__ import annotations

from pydantic import BaseModel, Field, field_validator, model_validator

from core.modules.account.features.activate.domain.rules import (
    PASSWORD_MAX_LENGTH,
    PASSWORD_MIN_LENGTH,
)
from core.shared.value_objects.email import Email, InvalidEmailError


class ActivateRequest(BaseModel):
    token: str = Field(min_length=1)
    email: str = Field(max_length=254)
    password: str = Field(min_length=PASSWORD_MIN_LENGTH, max_length=PASSWORD_MAX_LENGTH)
    password_confirmation: str = Field(min_length=1)

    @field_validator("email")
    @classmethod
    def _email_is_valid(cls, value: str) -> str:
        try:
            Email.parse(value)
        except InvalidEmailError as error:
            raise ValueError(str(error)) from error
        return value

    @model_validator(mode="after")
    def _passwords_match(self) -> ActivateRequest:
        if self.password != self.password_confirmation:
            raise ValueError("password and confirmation do not match")
        return self


class ActivateResponse(BaseModel):
    account_id: str
    user_id: str
    email: str
    user_status: str
