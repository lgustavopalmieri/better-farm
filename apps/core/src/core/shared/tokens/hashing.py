"""Hashing for single-use secret tokens.

The token is a 256-bit URL-safe random value, so a plain SHA-256 is enough: there is no
low-entropy input to brute-force, unlike a password (passwords live in the identity
provider, never here). We store only the hash and look a token up by hashing what the user
presents.
"""

from __future__ import annotations

import hashlib


def hash_token(raw: str) -> str:
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()
