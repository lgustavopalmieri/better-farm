"""Composition for HTTP-protocol concerns: the session cookie policy, built from config.

Cookie behaviour (Secure/SameSite/domain/TTL) is HTTP-transport policy, so it is assembled
here in the HTTP bootstrap — not in the generic ``create_app`` nor inlined in the entry point.
"""

from __future__ import annotations

from core.platform.config import (
    cookie_domain,
    cookie_samesite,
    cookie_secure,
    refresh_cookie_max_age,
    refresh_cookie_path,
)
from core.shared.http import CookiePolicy


def create_cookie_policy() -> CookiePolicy:
    """Build the session-cookie policy from the environment (12-factor)."""
    return CookiePolicy(
        secure=cookie_secure(),
        samesite=cookie_samesite(),
        domain=cookie_domain(),
        refresh_max_age=refresh_cookie_max_age(),
        refresh_path=refresh_cookie_path(),
    )
