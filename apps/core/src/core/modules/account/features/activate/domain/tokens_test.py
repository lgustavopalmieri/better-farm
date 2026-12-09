from __future__ import annotations

from datetime import UTC, datetime
from uuid import uuid4

from core.modules.account.features.activate.domain.rules import ACTIVATION_TOKEN_TTL
from core.modules.account.features.activate.domain.tokens import issue_activation_token
from core.modules.user.entity import UserId
from core.shared.clock.fake import FixedClock
from core.shared.ids.fake import SequentialIdGenerator
from core.shared.tokens import hash_token
from core.shared.tokens.fake import SequentialTokenGenerator

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


def test_issue_keeps_raw_secret_and_stores_matching_hash() -> None:
    issued = issue_activation_token(
        UserId(uuid4()),
        id_generator=SequentialIdGenerator(),
        token_generator=SequentialTokenGenerator(),
        clock=FixedClock(NOW),
    )
    assert issued.raw_token
    assert issued.token_hash == hash_token(issued.raw_token)
    assert issued.raw_token not in issued.token_hash


def test_issue_stamps_expiry_from_the_ttl_rule() -> None:
    issued = issue_activation_token(
        UserId(uuid4()),
        id_generator=SequentialIdGenerator(),
        token_generator=SequentialTokenGenerator(),
        clock=FixedClock(NOW),
    )
    assert issued.created_at == NOW
    assert issued.expires_at == NOW + ACTIVATION_TOKEN_TTL
