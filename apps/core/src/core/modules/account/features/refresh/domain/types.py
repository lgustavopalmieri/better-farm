"""Data contracts for the refresh slice: the refresh token in, a new session out."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RefreshInput:
    refresh_token: str


@dataclass(frozen=True)
class RefreshOutput:
    access_token: str
    refresh_token: str
    token_type: str
    expires_in: int
