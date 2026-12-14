from __future__ import annotations

from core.modules.account.features.me.application.usecase import MeUsecase
from core.modules.account.features.me.domain.types import AccountMembership, MeInput
from core.shared.identity import AuthenticatedIdentity
from core.shared.tests.unit_of_work import FakeUnitOfWork


class _FakeMembershipRepository:
    def __init__(self, memberships: list[AccountMembership]) -> None:
        self._memberships = memberships

    def list_for_user(self, user_id: str) -> list[AccountMembership]:
        return self._memberships


class _Context:
    def __init__(self, memberships: _FakeMembershipRepository) -> None:
        self.memberships = memberships


def _identity() -> AuthenticatedIdentity:
    return AuthenticatedIdentity(user_id="u1", subject="s1", email="maria@farm.com", name="Maria")


def test_me_returns_the_profile_and_every_membership() -> None:
    memberships = [
        AccountMembership(account_id="a1", account_name="Sitio A", role="owner"),
        AccountMembership(account_id="a2", account_name="Sitio B", role="manager"),
    ]
    usecase = MeUsecase(FakeUnitOfWork(_Context(_FakeMembershipRepository(memberships))))

    view = usecase.execute(MeInput(), _identity())

    assert view.user_id == "u1"
    assert view.email == "maria@farm.com"
    assert [m.account_id for m in view.memberships] == ["a1", "a2"]
    assert view.memberships[1].role == "manager"
