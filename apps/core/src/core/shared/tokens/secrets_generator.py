"""Real TokenGenerator: cryptographically secure, URL-safe secrets."""

from __future__ import annotations

import secrets

_TOKEN_BYTES = 32  # 256 bits of entropy


class SecretTokenGenerator:
    def generate(self) -> str:
        return secrets.token_urlsafe(_TOKEN_BYTES)
