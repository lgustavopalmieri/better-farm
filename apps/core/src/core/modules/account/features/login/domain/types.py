"""Data contracts for the login slice: the credentials in, the issued session out.

Login is a pure identity-provider exchange; the tokens come from the Authenticator port and
this slice does not read our database (ADR-0003).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LoginInput:
    email: str
    password: str


@dataclass(frozen=True)
class LoginOutput:
    access_token: str
    refresh_token: str
    token_type: str
    expires_in: int
