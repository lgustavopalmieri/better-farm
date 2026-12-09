"""Integration tests for the OpenFGA adapter against a real OpenFGA server (ADR-0011).

Proves the shipped model is accepted by OpenFGA and that an ``owner`` tuple grants the
derived account permissions — the exact decision the activation slice relies on.
"""

from __future__ import annotations

import pytest

from core.platform.authorization.openfga_authorization_provider import (
    OpenFgaAuthorizationProvider,
)
from core.shared.authorization.relations import account_ref, user_ref
from core.shared.authorization.types import AuthorizationTuple

pytestmark = pytest.mark.integration


def _owner(user_id: str, account_id: str) -> AuthorizationTuple:
    return AuthorizationTuple(
        user=user_ref(user_id), relation="owner", object=account_ref(account_id)
    )


def test_unassigned_user_is_denied(openfga_provider: OpenFgaAuthorizationProvider) -> None:
    check = AuthorizationTuple(
        user=user_ref("nobody"), relation="can_manage_account", object=account_ref("a")
    )
    assert openfga_provider.check(check) is False


def test_owner_tuple_grants_direct_relation_and_account_permissions(
    openfga_provider: OpenFgaAuthorizationProvider,
) -> None:
    openfga_provider.write_relationships([_owner("u1", "a1")])

    decisions = openfga_provider.batch_check(
        [
            _owner("u1", "a1"),
            AuthorizationTuple(
                user=user_ref("u1"), relation="can_manage_account", object=account_ref("a1")
            ),
            AuthorizationTuple(
                user=user_ref("u1"), relation="can_create_users", object=account_ref("a1")
            ),
            AuthorizationTuple(
                user=user_ref("u1"), relation="can_list_users", object=account_ref("a1")
            ),
            AuthorizationTuple(
                user=user_ref("u1"), relation="can_grant_permissions", object=account_ref("a1")
            ),
        ]
    )

    assert decisions == [True, True, True, True, True]


def test_permissions_do_not_leak_across_accounts_or_users(
    openfga_provider: OpenFgaAuthorizationProvider,
) -> None:
    openfga_provider.write_relationships([_owner("u1", "a1")])

    decisions = openfga_provider.batch_check(
        [
            AuthorizationTuple(
                user=user_ref("u1"), relation="can_manage_account", object=account_ref("a2")
            ),
            AuthorizationTuple(
                user=user_ref("u2"), relation="can_manage_account", object=account_ref("a1")
            ),
        ]
    )

    assert decisions == [False, False]


def test_delete_revokes_the_owner_relation(
    openfga_provider: OpenFgaAuthorizationProvider,
) -> None:
    openfga_provider.write_relationships([_owner("u1", "a1")])
    openfga_provider.delete_relationships([_owner("u1", "a1")])

    assert openfga_provider.check(_owner("u1", "a1")) is False
