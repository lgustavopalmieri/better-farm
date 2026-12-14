"""Shared HTTP concerns: the response envelope, its builders, and the auth session cookies."""

from core.shared.http.cookies import (
    ACCESS_TOKEN_COOKIE,
    REFRESH_COOKIE_PATH,
    REFRESH_TOKEN_COOKIE,
    CookiePolicy,
    default_cookie_policy,
    provide_cookie_policy,
    set_session_cookies,
)
from core.shared.http.response import ApiResponse, fail, ok

__all__ = [
    "ACCESS_TOKEN_COOKIE",
    "REFRESH_COOKIE_PATH",
    "REFRESH_TOKEN_COOKIE",
    "ApiResponse",
    "CookiePolicy",
    "default_cookie_policy",
    "fail",
    "ok",
    "provide_cookie_policy",
    "set_session_cookies",
]
