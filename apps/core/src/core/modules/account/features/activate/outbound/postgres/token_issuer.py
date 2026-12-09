"""SQLAlchemy activation-token issuer used by the account.created listener.

Manages its own transaction (a single, self-contained write): it replaces any outstanding
unused token for the user and inserts the freshly issued one. Replacing keeps delivery
idempotent-friendly — at-least-once redelivery converges on one valid token, the latest
emailed link — while only ever storing the hash.
"""

from __future__ import annotations

from sqlalchemy import Engine, delete, insert

from core.modules.account.features.activate.domain.types import IssuedActivationToken
from core.platform.database.postgres.tables import activation_tokens


class SqlAlchemyActivationTokenIssuer:
    def __init__(self, engine: Engine) -> None:
        self._engine = engine

    def issue(self, issued: IssuedActivationToken) -> None:
        with self._engine.begin() as connection:
            connection.execute(
                delete(activation_tokens).where(
                    activation_tokens.c.user_id == issued.user_id,
                    activation_tokens.c.consumed_at.is_(None),
                )
            )
            connection.execute(
                insert(activation_tokens).values(
                    id=issued.id,
                    user_id=issued.user_id,
                    token_hash=issued.token_hash,
                    expires_at=issued.expires_at,
                    created_at=issued.created_at,
                )
            )
