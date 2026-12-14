"""Application-layer ports for the refresh slice.

The shared ``Authenticator`` port validates the refresh token and returns the provider's
subject; this slice then reads our own user record by that subject to enforce that only an
active user may extend a session. The read is the only thing the unit of work exposes.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol
from uuid import UUID

from core.shared.unit_of_work import UnitOfWork


@dataclass(frozen=True)
class AuthenticatingUser:
    user_id: UUID
    status: str


class AuthenticatingUserRepository(Protocol):
    def find_by_subject(self, subject: str) -> AuthenticatingUser | None: ...


class RefreshContext(Protocol):
    users: AuthenticatingUserRepository


RefreshUnitOfWork = UnitOfWork[RefreshContext]
