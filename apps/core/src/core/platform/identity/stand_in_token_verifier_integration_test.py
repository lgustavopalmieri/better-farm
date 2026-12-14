from __future__ import annotations

from datetime import UTC, datetime
from uuid import UUID

import pytest
from sqlalchemy import Engine, update

from core.modules.account.features.create.application.usecase import CreateAccountUsecase
from core.modules.account.features.create.outbound.postgres.unit_of_work import (
    SqlAlchemyCreateAccountUnitOfWork,
)
from core.modules.user.entity import UserStatus
from core.platform.database.postgres.tables import users
from core.platform.identity.in_memory_identity_provisioner import (
    IdentityCredential,
    InMemoryAuthenticator,
    InMemoryIdentityProvisioner,
    StandInTokenVerifier,
)
from core.shared.clock.fake import FixedClock
from core.shared.identity.authentication import Credentials
from core.shared.identity.errors import InvalidAccessToken
from core.shared.identity.provisioning import AccountIdentityProvisioningInput
from core.shared.ids.uuid_generator import UuidGenerator
from core.shared.tests.factories.account import create_account_input

pytestmark = pytest.mark.integration

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)
PASSWORD = "s3cret-password"


def _seed_and_issue_access_token(
    engine: Engine, store: dict[str, IdentityCredential], access_sessions: dict[str, str]
) -> tuple[str, UUID, str]:
    output = CreateAccountUsecase(
        SqlAlchemyCreateAccountUnitOfWork(engine),
        id_generator=UuidGenerator(),
        clock=FixedClock(NOW),
    ).execute(create_account_input())
    result = InMemoryIdentityProvisioner(store).provision_account_identity(
        AccountIdentityProvisioningInput(
            account_id=str(output.account_id),
            user_id=str(output.owner_user_id),
            name="Maria",
            email=output.owner_email,
            password=PASSWORD,
        )
    )
    with engine.begin() as connection:
        connection.execute(
            update(users)
            .where(users.c.id == output.owner_user_id)
            .values(status=UserStatus.ACTIVE.value, idp_subject=result.subject)
        )
    session = InMemoryAuthenticator(store, {}, access_sessions).authenticate(
        Credentials(email=output.owner_email, password=PASSWORD)
    )
    return session.tokens.access_token, output.owner_user_id, result.subject


def test_verify_resolves_the_user_identity_from_our_database(db: Engine):
    store: dict[str, IdentityCredential] = {}
    access_sessions: dict[str, str] = {}
    access_token, user_id, subject = _seed_and_issue_access_token(db, store, access_sessions)

    identity = StandInTokenVerifier(db, access_sessions).verify(access_token)

    assert identity.user_id == str(user_id)
    assert identity.subject == subject
    assert identity.email == "maria@farm.com"


def test_verify_rejects_an_unknown_access_token(db: Engine):
    with pytest.raises(InvalidAccessToken):
        StandInTokenVerifier(db, {}).verify("not-a-real-token")
