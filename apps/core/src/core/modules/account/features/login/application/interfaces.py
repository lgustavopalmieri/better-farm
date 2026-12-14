"""Application-layer ports for the login slice.

Authentication uses the shared ``Authenticator`` port; then this slice reads our own user
record by the provider's subject to enforce that only an active user may sign in. The read is
the only thing the unit of work exposes (no writes).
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


class LoginContext(Protocol):
    users: AuthenticatingUserRepository


LoginUnitOfWork = UnitOfWork[LoginContext]
