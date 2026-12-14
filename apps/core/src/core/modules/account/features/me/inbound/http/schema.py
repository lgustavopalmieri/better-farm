"""Response schema for GET /me: the caller's profile and their account memberships."""

from __future__ import annotations

from pydantic import BaseModel


class AccountMembershipResponse(BaseModel):
    account_id: str
    account_name: str
    role: str


class MeResponse(BaseModel):
    user_id: str
    email: str
    name: str
    memberships: list[AccountMembershipResponse]
