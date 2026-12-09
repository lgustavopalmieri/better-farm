from __future__ import annotations

from core.shared.tokens.hashing import hash_token


def test_hash_is_deterministic_and_hex_sha256() -> None:
    first = hash_token("a-secret")
    second = hash_token("a-secret")
    assert first == second
    assert len(first) == 64
    assert int(first, 16) >= 0


def test_different_tokens_hash_differently() -> None:
    assert hash_token("one") != hash_token("two")


def test_hash_hides_the_raw_token() -> None:
    assert "a-secret" not in hash_token("a-secret")
