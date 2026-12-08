"""Account entity — the tenant: the isolation boundary that owns production units.

Pure data, no behavior. Building and validation live in the features that own them.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import NewType
from uuid import UUID

AccountId = NewType("AccountId", UUID)

ACCOUNT_NAME_MAX_LEN = 120


class AccountStatus(str, Enum):
    ACTIVE = "active"
    SUSPENDED = "suspended"


@dataclass
class Account:
    id: AccountId
    name: str
    status: AccountStatus
    created_at: datetime
