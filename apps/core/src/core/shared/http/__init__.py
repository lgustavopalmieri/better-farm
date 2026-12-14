"""Shared HTTP concerns: the response envelope, the auth cookies, and the auth dependency."""

from core.shared.http.auth import require_identity
from core.shared.http.cookies import (
    ACCESS_TOKEN_COOKIE,
    REFRESH_COOKIE_PATH,
    REFRESH_TOKEN_COOKIE,
    CookiePolicy,
    clear_session_cookies,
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
    "clear_session_cookies",
    "default_cookie_policy",
    "fail",
    "ok",
    "provide_cookie_policy",
    "require_identity",
    "set_session_cookies",
]
