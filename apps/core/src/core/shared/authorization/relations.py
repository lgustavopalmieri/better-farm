"""The authorization relations and permissions for the account resource.

MVP scope: the founding owner holds ``owner`` on their account, and the account
permissions derive from ``owner`` in the OpenFGA model. Farm-resource relations arrive
with those features.
"""

from __future__ import annotations

USER_TYPE = "user"
ACCOUNT_TYPE = "account"

ACCOUNT_RELATION_OWNER = "owner"

PERMISSION_MANAGE_ACCOUNT = "can_manage_account"
PERMISSION_CREATE_USERS = "can_create_users"
PERMISSION_LIST_USERS = "can_list_users"
PERMISSION_GRANT_PERMISSIONS = "can_grant_permissions"

ACCOUNT_PERMISSIONS = (
    PERMISSION_MANAGE_ACCOUNT,
    PERMISSION_CREATE_USERS,
    PERMISSION_LIST_USERS,
    PERMISSION_GRANT_PERMISSIONS,
)


def user_ref(user_id: str) -> str:
    return f"{USER_TYPE}:{user_id}"


def account_ref(account_id: str) -> str:
    return f"{ACCOUNT_TYPE}:{account_id}"
