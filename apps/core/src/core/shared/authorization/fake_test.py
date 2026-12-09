from __future__ import annotations

from core.shared.authorization.fake import InMemoryAuthorizationProvider
from core.shared.authorization.relations import account_ref, user_ref
from core.shared.authorization.types import AuthorizationTuple


def _owner_tuple() -> AuthorizationTuple:
    return AuthorizationTuple(
        user=user_ref("u1"), relation="owner", object=account_ref("a1")
    )


def test_owner_tuple_grants_the_direct_relation() -> None:
    pdp = InMemoryAuthorizationProvider()
    pdp.write_relationships([_owner_tuple()])
    assert pdp.check(_owner_tuple()) is True


def test_owner_implies_account_permissions() -> None:
    pdp = InMemoryAuthorizationProvider()
    pdp.write_relationships([_owner_tuple()])
    allowed = pdp.batch_check(
        [
            AuthorizationTuple(
                user=user_ref("u1"), relation="can_manage_account", object=account_ref("a1")
            ),
            AuthorizationTuple(
                user=user_ref("u1"), relation="can_create_users", object=account_ref("a1")
            ),
        ]
    )
    assert allowed == [True, True]


def test_permission_does_not_leak_across_accounts_or_users() -> None:
    pdp = InMemoryAuthorizationProvider()
    pdp.write_relationships([_owner_tuple()])
    other_account = AuthorizationTuple(
        user=user_ref("u1"), relation="can_manage_account", object=account_ref("a2")
    )
    other_user = AuthorizationTuple(
        user=user_ref("u2"), relation="can_manage_account", object=account_ref("a1")
    )
    assert pdp.check(other_account) is False
    assert pdp.check(other_user) is False


def test_delete_revokes_the_relation() -> None:
    pdp = InMemoryAuthorizationProvider()
    pdp.write_relationships([_owner_tuple()])
    pdp.delete_relationships([_owner_tuple()])
    assert pdp.check(_owner_tuple()) is False
