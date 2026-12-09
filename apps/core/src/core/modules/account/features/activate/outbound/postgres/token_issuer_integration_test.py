from __future__ import annotations

from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

import pytest
from sqlalchemy import Engine, func, insert, select

from core.modules.account.features.activate.domain.types import IssuedActivationToken
from core.modules.account.features.activate.outbound.postgres.token_issuer import (
    SqlAlchemyActivationTokenIssuer,
)
from core.modules.account.features.create.application.usecase import CreateAccountUsecase
from core.modules.account.features.create.outbound.postgres.unit_of_work import (
    SqlAlchemyCreateAccountUnitOfWork,
)
from core.modules.user.entity import UserId
from core.platform.database.postgres.tables import activation_tokens
from core.shared.clock.fake import FixedClock
from core.shared.ids.uuid_generator import UuidGenerator
from core.shared.tests.factories.account import create_account_input

pytestmark = pytest.mark.integration

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


def _seed_owner(engine: Engine) -> UUID:
    output = CreateAccountUsecase(
        SqlAlchemyCreateAccountUnitOfWork(engine),
        id_generator=UuidGenerator(),
        clock=FixedClock(NOW),
    ).execute(create_account_input())
    return output.owner_user_id


def _issued(user_id: UUID, token_hash: str) -> IssuedActivationToken:
    return IssuedActivationToken(
        id=uuid4(),
        user_id=UserId(user_id),
        raw_token="raw-not-stored",
        token_hash=token_hash,
        expires_at=NOW + timedelta(hours=24),
        created_at=NOW,
    )


def _hashes(engine: Engine) -> list[str]:
    with engine.connect() as connection:
        return connection.execute(select(activation_tokens.c.token_hash)).scalars().all()


def _count(engine: Engine) -> int:
    with engine.connect() as connection:
        return connection.execute(
            select(func.count()).select_from(activation_tokens)
        ).scalar_one()


def test_issue_inserts_the_token_row(db: Engine):
    user_id = _seed_owner(db)

    SqlAlchemyActivationTokenIssuer(db).issue(_issued(user_id, "hash-1"))

    assert _hashes(db) == ["hash-1"]


def test_reissue_replaces_the_outstanding_unused_token(db: Engine):
    user_id = _seed_owner(db)
    issuer = SqlAlchemyActivationTokenIssuer(db)

    issuer.issue(_issued(user_id, "hash-1"))
    issuer.issue(_issued(user_id, "hash-2"))

    # The previous unused token is replaced: only the latest remains valid.
    assert _hashes(db) == ["hash-2"]


def test_reissue_preserves_an_already_consumed_token(db: Engine):
    user_id = _seed_owner(db)
    with db.begin() as connection:
        connection.execute(
            insert(activation_tokens).values(
                id=uuid4(),
                user_id=user_id,
                token_hash="hash-consumed",
                expires_at=NOW + timedelta(hours=1),
                consumed_at=NOW,
                created_at=NOW,
            )
        )

    SqlAlchemyActivationTokenIssuer(db).issue(_issued(user_id, "hash-new"))

    # A consumed token is history, not an outstanding one: it stays, alongside the new token.
    assert _count(db) == 2
    assert set(_hashes(db)) == {"hash-consumed", "hash-new"}
