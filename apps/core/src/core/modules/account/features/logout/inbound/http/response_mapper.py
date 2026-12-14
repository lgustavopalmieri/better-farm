"""HTTP response mapper for /logout: clears the session cookies and returns the envelope.

Logout has no business error to map — the auth dependency handles 401 and the stand-in sign-out
is idempotent — so it only builds the success response (which carries no data).
"""

from __future__ import annotations

from fastapi.responses import JSONResponse

from core.shared.http import CookiePolicy, clear_session_cookies, ok


def success(*, policy: CookiePolicy) -> JSONResponse:
    response = ok(None, status=200)
    clear_session_cookies(response, policy=policy)
    return response
