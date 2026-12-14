"""Response schema for /refresh.

There is no request body: the refresh token is read from its httpOnly cookie, never the body.
On success the new tokens go back into cookies, so the body carries only session metadata.
"""

from __future__ import annotations

from pydantic import BaseModel


class RefreshResponse(BaseModel):
    token_type: str
    expires_in: int
