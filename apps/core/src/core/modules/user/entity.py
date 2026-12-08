"""User entity — a person/identity. The password lives in the IdP, never here.

Pure data, no behavior. Building and validation live in the features that own them.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import NewType
from uuid import UUID

from core.shared.value_objects.email import Email

UserId = NewType("UserId", UUID)
IdpSubject = NewType("IdpSubject", str)  # the IdP ``sub``, bound on activation

USER_NAME_MAX_LEN = 120


class UserStatus(str, Enum):
    PENDING_ACTIVATION = "pending_activation"
    ACTIVE = "active"
    DISABLED = "disabled"


@dataclass
class User:
    id: UserId
    email: Email
    name: str
    status: UserStatus
    created_at: datetime
    idp_subject: IdpSubject | None = None
