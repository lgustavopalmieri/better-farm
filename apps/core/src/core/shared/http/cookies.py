"""Auth session cookies: carry the tokens in httpOnly cookies instead of the response body.

Keeping the access and refresh tokens in httpOnly cookies means page JavaScript cannot read
them, so an XSS flaw cannot read a session out of the response or the document. ``Secure`` and
``SameSite`` are policy from config. The refresh cookie is scoped to the refresh path, so the
browser only sends it when refreshing — limiting where that longer-lived secret travels.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from fastapi import Request, Response

ACCESS_TOKEN_COOKIE = "access_token"
REFRESH_TOKEN_COOKIE = "refresh_token"
REFRESH_COOKIE_PATH = "/refresh"

SameSite = Literal["lax", "strict", "none"]


@dataclass(frozen=True)
class CookiePolicy:
    secure: bool
    samesite: SameSite
    domain: str | None
    refresh_max_age: int  # seconds the refresh cookie persists
    refresh_path: str = REFRESH_COOKIE_PATH


def default_cookie_policy() -> CookiePolicy:
    """Conservative fallback for when the app did not configure one (prod-safe)."""
    return CookiePolicy(secure=True, samesite="lax", domain=None, refresh_max_age=30 * 24 * 3600)


def provide_cookie_policy(request: Request) -> CookiePolicy:
    """FastAPI dependency: the policy set from config at startup, else the safe fallback."""
    return getattr(request.app.state, "cookie_policy", None) or default_cookie_policy()


def set_session_cookies(
    response: Response,
    *,
    access_token: str,
    refresh_token: str,
    access_max_age: int,
    policy: CookiePolicy,
) -> None:
    response.set_cookie(
        ACCESS_TOKEN_COOKIE,
        access_token,
        max_age=access_max_age,
        path="/",
        httponly=True,
        secure=policy.secure,
        samesite=policy.samesite,
        domain=policy.domain,
    )
    response.set_cookie(
        REFRESH_TOKEN_COOKIE,
        refresh_token,
        max_age=policy.refresh_max_age,
        path=policy.refresh_path,
        httponly=True,
        secure=policy.secure,
        samesite=policy.samesite,
        domain=policy.domain,
    )


def clear_session_cookies(response: Response, *, policy: CookiePolicy) -> None:
    response.delete_cookie(
        ACCESS_TOKEN_COOKIE,
        path="/",
        domain=policy.domain,
        secure=policy.secure,
        httponly=True,
        samesite=policy.samesite,
    )
    response.delete_cookie(
        REFRESH_TOKEN_COOKIE,
        path=policy.refresh_path,
        domain=policy.domain,
        secure=policy.secure,
        httponly=True,
        samesite=policy.samesite,
    )
