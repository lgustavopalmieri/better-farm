from __future__ import annotations

from http.cookies import SimpleCookie

from fastapi.responses import JSONResponse

from core.shared.http.cookies import (
    ACCESS_TOKEN_COOKIE,
    REFRESH_COOKIE_PATH,
    REFRESH_TOKEN_COOKIE,
    CookiePolicy,
    clear_session_cookies,
    default_cookie_policy,
    set_session_cookies,
)


def _policy(**overrides: object) -> CookiePolicy:
    data: dict[str, object] = {
        "secure": True,
        "samesite": "lax",
        "domain": None,
        "refresh_max_age": 3600,
    }
    data.update(overrides)
    return CookiePolicy(**data)  # type: ignore[arg-type]


def _cookies(response: JSONResponse) -> SimpleCookie:
    jar: SimpleCookie = SimpleCookie()
    for key, value in response.raw_headers:
        if key == b"set-cookie":
            jar.load(value.decode())
    return jar


def test_access_and_refresh_tokens_are_set_as_httponly_cookies() -> None:
    response = JSONResponse(content={})

    set_session_cookies(
        response,
        access_token="an-access-token",
        refresh_token="a-refresh-token",
        access_max_age=900,
        policy=_policy(),
    )

    jar = _cookies(response)
    access = jar[ACCESS_TOKEN_COOKIE]
    assert access.value == "an-access-token"
    assert access["httponly"] and access["secure"]
    assert access["samesite"] == "lax"
    assert access["path"] == "/"
    assert access["max-age"] == "900"

    refresh = jar[REFRESH_TOKEN_COOKIE]
    assert refresh.value == "a-refresh-token"
    assert refresh["httponly"]
    assert refresh["path"] == REFRESH_COOKIE_PATH
    assert refresh["max-age"] == "3600"


def test_insecure_policy_omits_the_secure_flag() -> None:
    response = JSONResponse(content={})

    set_session_cookies(
        response,
        access_token="a",
        refresh_token="r",
        access_max_age=60,
        policy=_policy(secure=False),
    )

    assert not _cookies(response)[ACCESS_TOKEN_COOKIE]["secure"]


def test_default_policy_is_secure_and_lax() -> None:
    policy = default_cookie_policy()
    assert policy.secure is True
    assert policy.samesite == "lax"


def test_clear_session_cookies_expires_both_cookies() -> None:
    response = JSONResponse(content={})

    clear_session_cookies(response, policy=_policy())

    jar = _cookies(response)
    assert jar[ACCESS_TOKEN_COOKIE]["max-age"] == "0"
    assert jar[ACCESS_TOKEN_COOKIE]["path"] == "/"
    assert jar[REFRESH_TOKEN_COOKIE]["max-age"] == "0"
    assert jar[REFRESH_TOKEN_COOKIE]["path"] == REFRESH_COOKIE_PATH


def test_refresh_cookie_path_follows_the_policy() -> None:
    response = JSONResponse(content={})

    set_session_cookies(
        response,
        access_token="a",
        refresh_token="r",
        access_max_age=60,
        policy=_policy(refresh_path="/api/refresh"),
    )

    jar = _cookies(response)
    assert jar[REFRESH_TOKEN_COOKIE]["path"] == "/api/refresh"
    assert jar[ACCESS_TOKEN_COOKIE]["path"] == "/"


def test_clear_uses_the_policy_refresh_path() -> None:
    response = JSONResponse(content={})

    clear_session_cookies(response, policy=_policy(refresh_path="/api/refresh"))

    assert _cookies(response)[REFRESH_TOKEN_COOKIE]["path"] == "/api/refresh"


def test_default_policy_scopes_refresh_to_the_refresh_path() -> None:
    assert default_cookie_policy().refresh_path == REFRESH_COOKIE_PATH
