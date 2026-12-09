"""Data contracts for the activate (set-password) slice: the request, the result, and the
issued token.

The token's raw secret is emailed once and never stored; only its hash is persisted.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from core.modules.user.entity import UserId


@dataclass(frozen=True)
class IssuedActivationToken:
    id: UUID
    user_id: UserId
    raw_token: str  # emailed to the owner, never persisted
    token_hash: str  # the only form stored
    expires_at: datetime
    created_at: datetime


@dataclass(frozen=True)
class ActivationRequest:
    token: str
    email: str  # confirmation only; the token authorizes
    password: str


@dataclass(frozen=True)
class ActivationResult:
    account_id: str
    user_id: str
    email: str
    user_status: str
