"""Pure domain logic for issuing an activation token.

Generates a high-entropy secret, keeps the raw value (to email) and its hash (to store),
and stamps an expiry from the TTL rule. No I/O: persistence and emailing are the listener's
job.
"""

from __future__ import annotations

from core.modules.account.features.activate.domain import rules
from core.modules.account.features.activate.domain.types import IssuedActivationToken
from core.modules.user.entity import UserId
from core.shared.clock import Clock
from core.shared.ids import IdGenerator
from core.shared.tokens import TokenGenerator, hash_token


def issue_activation_token(
    user_id: UserId,
    *,
    id_generator: IdGenerator,
    token_generator: TokenGenerator,
    clock: Clock,
) -> IssuedActivationToken:
    now = clock.now()
    raw = token_generator.generate()
    return IssuedActivationToken(
        id=id_generator.generate(),
        user_id=user_id,
        raw_token=raw,
        token_hash=hash_token(raw),
        expires_at=now + rules.ACTIVATION_TOKEN_TTL,
        created_at=now,
    )
