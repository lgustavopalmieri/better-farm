"""Application-layer ports for the activate slice.

Two sides share the activation-token table: the listener issues tokens (``ActivationTokenIssuer``),
and the set-password use case reads and consumes them plus activates the owner (the unit of
work context). Adapters in ``outbound`` implement these; the identity and authorization
ports are shared.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Protocol
from uuid import UUID

from core.modules.account.features.activate.domain.types import IssuedActivationToken
from core.shared.unit_of_work import UnitOfWork


@dataclass(frozen=True)
class StoredActivationToken:
    id: UUID
    user_id: UUID
    expires_at: datetime
    consumed_at: datetime | None


@dataclass(frozen=True)
class OwnerActivationView:
    user_id: UUID
    account_id: UUID
    email: str
    name: str
    status: str


class ActivationTokenIssuer(Protocol):
    """Write side used by the account.created listener: (re)issue a user's token."""

    def issue(self, issued: IssuedActivationToken) -> None: ...


class ActivationTokenRepository(Protocol):
    def find_by_hash(self, token_hash: str) -> StoredActivationToken | None: ...

    def consume(self, token_id: UUID, consumed_at: datetime) -> bool:
        """Mark the token used only if it still is unused; returns whether it did."""
        ...


class OwnerActivationRepository(Protocol):
    def find_owner_for_activation(self, user_id: UUID) -> OwnerActivationView | None: ...

    def activate(self, user_id: UUID, *, subject: str) -> None: ...


class ActivateOwnerContext(Protocol):
    """The reads and writes available inside one activation transaction."""

    tokens: ActivationTokenRepository
    owners: OwnerActivationRepository


ActivateOwnerUnitOfWork = UnitOfWork[ActivateOwnerContext]
