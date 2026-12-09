from __future__ import annotations

from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

import pytest
from sqlalchemy import Engine, insert, select

from core.modules.account.features.activate.outbound.postgres.unit_of_work import (
    SqlAlchemyActivateOwnerUnitOfWork,
)
from core.modules.account.features.create.application.usecase import CreateAccountUsecase
from core.modules.account.features.create.outbound.postgres.unit_of_work import (
    SqlAlchemyCreateAccountUnitOfWork,
)
from core.platform.database.postgres.tables import activation_tokens, users
from core.shared.clock.fake import FixedClock
from core.shared.ids.uuid_generator import UuidGenerator
from core.shared.tests.factories.account import create_account_input
from core.shared.tokens import hash_token

pytestmark = pytest.mark.integration

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


def _seed_owner(engine: Engine) -> tuple[UUID, UUID]:
    output = CreateAccountUsecase(
        SqlAlchemyCreateAccountUnitOfWork(engine),
        id_generator=UuidGenerator(),
        clock=FixedClock(NOW),
    ).execute(create_account_input())
    return output.account_id, output.owner_user_id


def _insert_token(
    engine: Engine,
    user_id: UUID,
    *,
    token_hash: str,
    consumed_at: datetime | None = None,
) -> None:
    with engine.begin() as connection:
        connection.execute(
            insert(activation_tokens).values(
                id=uuid4(),
                user_id=user_id,
                token_hash=token_hash,
                expires_at=NOW + timedelta(hours=1),
                consumed_at=consumed_at,
                created_at=NOW,
            )
        )


def test_find_by_hash_returns_the_stored_token(db: Engine):
    _, user_id = _seed_owner(db)
    _insert_token(db, user_id, token_hash=hash_token("secret"))

    with SqlAlchemyActivateOwnerUnitOfWork(db) as ctx:
        stored = ctx.tokens.find_by_hash(hash_token("secret"))

    assert stored is not None
    assert stored.user_id == user_id
    assert stored.consumed_at is None


def test_find_by_hash_returns_none_when_no_token_matches(db: Engine):
    with SqlAlchemyActivateOwnerUnitOfWork(db) as ctx:
        assert ctx.tokens.find_by_hash(hash_token("absent")) is None


def test_consume_marks_the_token_then_rejects_a_second_consume(db: Engine):
    _, user_id = _seed_owner(db)
    _insert_token(db, user_id, token_hash=hash_token("secret"))

    with SqlAlchemyActivateOwnerUnitOfWork(db) as ctx:
        stored = ctx.tokens.find_by_hash(hash_token("secret"))
        assert stored is not None
        assert ctx.tokens.consume(stored.id, NOW) is True

    with SqlAlchemyActivateOwnerUnitOfWork(db) as ctx:
        # Already consumed: the guarded update matches no row.
        assert ctx.tokens.consume(stored.id, NOW) is False

    with db.connect() as connection:
        consumed_at = connection.execute(
            select(activation_tokens.c.consumed_at)
        ).scalar_one()
    assert consumed_at is not None


def test_find_owner_for_activation_joins_the_user_and_its_account(db: Engine):
    account_id, user_id = _seed_owner(db)

    with SqlAlchemyActivateOwnerUnitOfWork(db) as ctx:
        owner = ctx.owners.find_owner_for_activation(user_id)

    assert owner is not None
    assert owner.user_id == user_id
    assert owner.account_id == account_id
    assert owner.email == "maria@farm.com"
    assert owner.status == "pending_activation"


def test_find_owner_for_activation_returns_none_for_an_unknown_user(db: Engine):
    with SqlAlchemyActivateOwnerUnitOfWork(db) as ctx:
        assert ctx.owners.find_owner_for_activation(uuid4()) is None


def test_activate_sets_the_user_active_and_binds_the_subject(db: Engine):
    _, user_id = _seed_owner(db)

    with SqlAlchemyActivateOwnerUnitOfWork(db) as ctx:
        ctx.owners.activate(user_id, subject="idp-subject-1")

    with db.connect() as connection:
        row = connection.execute(
            select(users.c.status, users.c.idp_subject).where(users.c.id == user_id)
        ).one()
    assert row.status == "active"
    assert row.idp_subject == "idp-subject-1"
