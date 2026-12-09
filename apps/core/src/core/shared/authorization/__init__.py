"""Shared authorization capability: the PDP port, its tuples, relations, and errors."""

from core.shared.authorization.authorization import AuthorizationProvider
from core.shared.authorization.errors import (
    AuthorizationCheckFailed,
    AuthorizationError,
    AuthorizationWriteFailed,
)
from core.shared.authorization.relations import (
    ACCOUNT_RELATION_OWNER,
    account_ref,
    user_ref,
)
from core.shared.authorization.types import AuthorizationTuple

__all__ = [
    "ACCOUNT_RELATION_OWNER",
    "AuthorizationCheckFailed",
    "AuthorizationError",
    "AuthorizationProvider",
    "AuthorizationTuple",
    "AuthorizationWriteFailed",
    "account_ref",
    "user_ref",
]
