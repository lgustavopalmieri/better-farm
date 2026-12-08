"""Membership entity — binds a user to an account with a role.

Pure data, no behavior. The canonical mirror of the OpenFGA tuple
``(user, role, account)`` (ADR-0004).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import NewType
from uuid import UUID

from core.modules.account.entity import AccountId
from core.modules.role.entity import Role
from core.modules.user.entity import UserId

MembershipId = NewType("MembershipId", UUID)


class MembershipStatus(str, Enum):
    PENDING = "pending"
    ACTIVE = "active"
    REVOKED = "revoked"


@dataclass
class Membership:
    id: MembershipId
    account_id: AccountId
    user_id: UserId
    role: Role
    status: MembershipStatus
    created_at: datetime
