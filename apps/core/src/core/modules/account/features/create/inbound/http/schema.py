"""Request/response schemas. Pydantic validates the request shape and aggregates field
errors into a 422 (the inbound layer's job); the domain enforces the business rules.
"""

from __future__ import annotations

from pydantic import BaseModel, Field, field_validator

from core.shared.value_objects.email import Email, InvalidEmailError


class CreateAccountRequest(BaseModel):
    account_name: str = Field(min_length=1, max_length=120)
    owner_name: str = Field(min_length=1, max_length=120)
    owner_email: str = Field(max_length=254)

    @field_validator("owner_email")
    @classmethod
    def _email_is_valid(cls, value: str) -> str:
        try:
            Email.parse(value)
        except InvalidEmailError as error:
            raise ValueError(str(error)) from error
        return value


class CreateAccountResponse(BaseModel):
    account_id: str
    owner_user_id: str
    owner_email: str
    account_status: str
    owner_status: str
