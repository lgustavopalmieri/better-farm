from __future__ import annotations

from collections.abc import Sequence
from dataclasses import replace
from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

import pytest

from core.modules.account.features.activate.application.interfaces import (
    OwnerActivationView,
    StoredActivationToken,
)
from core.modules.account.features.activate.application.usecase import ActivateOwnerUsecase
from core.modules.account.features.activate.domain.errors import (
    ActivationEmailMismatch,
    ActivationTokenAlreadyUsed,
    ActivationTokenExpired,
    InvalidActivationToken,
    OwnerAlreadyActive,
)
from core.modules.account.features.activate.domain.types import ActivationRequest
from core.modules.user.entity import UserStatus
from core.shared.authorization import (
    ACCOUNT_RELATION_OWNER,
    AuthorizationTuple,
    account_ref,
    user_ref,
)
from core.shared.authorization.errors import AuthorizationWriteFailed
from core.shared.authorization.fake import InMemoryAuthorizationProvider
from core.shared.authorization.types import AuthorizationTuple as Tuple
from core.shared.clock.fake import FixedClock
from core.shared.identity.fake import InMemoryIdentityProvisioner
from core.shared.tests.unit_of_work import FakeUnitOfWork
from core.shared.tokens import hash_token

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)
RAW_TOKEN = "a-secret-token"
USER_ID = uuid4()
ACCOUNT_ID = uuid4()


class _FakeTokenRepository:
    def __init__(self, stored: StoredActivationToken | None) -> None:
        self._by_hash: dict[str, StoredActivationToken] = {}
        if stored is not None:
            self._by_hash[hash_token(RAW_TOKEN)] = stored
        self.consumed: list[UUID] = []

    def find_by_hash(self, token_hash: str) -> StoredActivationToken | None:
        return self._by_hash.get(token_hash)

    def consume(self, token_id: UUID, consumed_at: datetime) -> bool:
        for key, stored in self._by_hash.items():
            if stored.id == token_id and stored.consumed_at is None:
                self._by_hash[key] = replace(stored, consumed_at=consumed_at)
                self.consumed.append(token_id)
                return True
        return False


class _FakeOwnerRepository:
    def __init__(self, view: OwnerActivationView | None) -> None:
        self._view = view
        self.activated: list[tuple[UUID, str]] = []

    def find_owner_for_activation(self, user_id: UUID) -> OwnerActivationView | None:
        if self._view is not None and self._view.user_id == user_id:
            return self._view
        return None

    def activate(self, user_id: UUID, *, subject: str) -> None:
        self.activated.append((user_id, subject))


class _Context:
    def __init__(self, tokens: _FakeTokenRepository, owners: _FakeOwnerRepository) -> None:
        self.tokens = tokens
        self.owners = owners


class _RaisingAuthorizationProvider:
    def write_relationships(self, relationships: Sequence[Tuple]) -> None:
        raise AuthorizationWriteFailed()

    def delete_relationships(self, relationships: Sequence[Tuple]) -> None:
        pass

    def check(self, relationship: Tuple) -> bool:
        return False

    def batch_check(self, checks: Sequence[Tuple]) -> list[bool]:
        return [False for _ in checks]


def _stored(
    *, consumed_at: datetime | None = None, expires_at: datetime | None = None
) -> StoredActivationToken:
    return StoredActivationToken(
        id=uuid4(),
        user_id=USER_ID,
        expires_at=expires_at or (NOW + timedelta(hours=1)),
        consumed_at=consumed_at,
    )


def _view(*, status: str = UserStatus.PENDING_ACTIVATION.value) -> OwnerActivationView:
    return OwnerActivationView(
        user_id=USER_ID,
        account_id=ACCOUNT_ID,
        email="maria@farm.com",
        name="Maria",
        status=status,
    )


def _request(**overrides: str) -> ActivationRequest:
    data = {"token": RAW_TOKEN, "email": "maria@farm.com", "password": "s3cret-pass"}
    data.update(overrides)
    return ActivationRequest(**data)


def _usecase(
    tokens: _FakeTokenRepository,
    owners: _FakeOwnerRepository,
    *,
    identity: InMemoryIdentityProvisioner | None = None,
    authorization: object | None = None,
) -> tuple[ActivateOwnerUsecase, InMemoryIdentityProvisioner, object]:
    identity = identity or InMemoryIdentityProvisioner()
    authorization = authorization or InMemoryAuthorizationProvider()
    usecase = ActivateOwnerUsecase(
        FakeUnitOfWork(_Context(tokens, owners)),
        identity_provisioner=identity,
        authorization_provider=authorization,
        clock=FixedClock(NOW),
    )
    return usecase, identity, authorization


def test_activation_provisions_identity_grants_ownership_and_activates_user() -> None:
    tokens = _FakeTokenRepository(_stored())
    owners = _FakeOwnerRepository(_view())
    usecase, identity, authorization = _usecase(tokens, owners)

    result = usecase.execute(_request())

    assert result.user_status == UserStatus.ACTIVE.value
    assert result.account_id == str(ACCOUNT_ID)
    # identity provisioned with the submitted password.
    assert len(identity.provisioned) == 1
    assert identity.provisioned[0].email == "maria@farm.com"
    assert identity.provisioned[0].password == "s3cret-pass"
    # owner tuple written and the derived account permission now holds.
    owner_tuple = AuthorizationTuple(
        user=user_ref(str(USER_ID)),
        relation=ACCOUNT_RELATION_OWNER,
        object=account_ref(str(ACCOUNT_ID)),
    )
    assert authorization.check(owner_tuple) is True
    # user activated with the subject returned by the identity provider.
    assert owners.activated == [(USER_ID, "subject-1")]
    assert tokens.consumed  # token was consumed


def test_unknown_token_is_rejected() -> None:
    usecase, _, _ = _usecase(_FakeTokenRepository(None), _FakeOwnerRepository(_view()))
    with pytest.raises(InvalidActivationToken):
        usecase.execute(_request())


def test_expired_token_is_rejected() -> None:
    tokens = _FakeTokenRepository(_stored(expires_at=NOW - timedelta(seconds=1)))
    usecase, identity, _ = _usecase(tokens, _FakeOwnerRepository(_view()))
    with pytest.raises(ActivationTokenExpired):
        usecase.execute(_request())
    assert identity.provisioned == []


def test_already_consumed_token_is_rejected() -> None:
    tokens = _FakeTokenRepository(_stored(consumed_at=NOW - timedelta(minutes=5)))
    usecase, _, _ = _usecase(tokens, _FakeOwnerRepository(_view()))
    with pytest.raises(ActivationTokenAlreadyUsed):
        usecase.execute(_request())


def test_email_that_does_not_match_the_token_user_is_rejected() -> None:
    usecase, identity, _ = _usecase(_FakeTokenRepository(_stored()), _FakeOwnerRepository(_view()))
    with pytest.raises(ActivationEmailMismatch):
        usecase.execute(_request(email="intruder@evil.com"))
    assert identity.provisioned == []


def test_already_active_owner_is_rejected() -> None:
    owners = _FakeOwnerRepository(_view(status=UserStatus.ACTIVE.value))
    usecase, _, _ = _usecase(_FakeTokenRepository(_stored()), owners)
    with pytest.raises(OwnerAlreadyActive):
        usecase.execute(_request())


def test_authorization_failure_rolls_back_the_identity_and_leaves_user_pending() -> None:
    tokens = _FakeTokenRepository(_stored())
    owners = _FakeOwnerRepository(_view())
    usecase, identity, _ = _usecase(
        tokens, owners, authorization=_RaisingAuthorizationProvider()
    )

    with pytest.raises(AuthorizationWriteFailed):
        usecase.execute(_request())

    # Saga compensation: the identity credential created before the failure is removed,
    # and the user is never activated nor the token consumed.
    assert identity.deleted == [(str(ACCOUNT_ID), str(USER_ID))]
    assert owners.activated == []
    assert tokens.consumed == []
