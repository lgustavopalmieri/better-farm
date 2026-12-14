"""Base for every private use case: it requires an authenticated caller.

Authentication is done upstream by the inbound adapter (its ``TokenVerifier`` produces the
``AuthenticatedIdentity``); this base does NOT validate tokens. It only makes the identity a
mandatory input to ``execute``, so no protected use case runs without a known caller — on any
protocol (HTTP, a future one, or the agent calling it as a tool). Self-actions (``logout``,
``GET /me``) extend this directly; resource actions extend ``AuthorizedUsecase``, which adds the
OpenFGA permission gate (built with the first feature that needs it).
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from core.shared.identity.token_verifier import AuthenticatedIdentity

TInput = TypeVar("TInput")
TOutput = TypeVar("TOutput")


class AuthenticatedUsecase(ABC, Generic[TInput, TOutput]):
    def execute(self, data: TInput, identity: AuthenticatedIdentity) -> TOutput:
        return self._handle(data, identity)

    @abstractmethod
    def _handle(self, data: TInput, identity: AuthenticatedIdentity) -> TOutput: ...
