"""Composition for the identity adapters (provisioning, authentication, token verification)."""

from __future__ import annotations

from sqlalchemy import Engine

from core.platform.identity.in_memory_identity_provisioner import (
    InMemoryAuthenticator,
    InMemoryIdentityProvisioner,
    StandInTokenVerifier,
)


def create_identity_provisioner() -> InMemoryIdentityProvisioner:
    """The in-memory stand-in, bound to the shared process-level credential store."""
    return InMemoryIdentityProvisioner()


def create_authenticator() -> InMemoryAuthenticator:
    """The in-memory stand-in authenticator, bound to the same shared credential store."""
    return InMemoryAuthenticator()


def create_token_verifier(engine: Engine) -> StandInTokenVerifier:
    """The stand-in verifier: introspects the process session store, resolves identity from DB."""
    return StandInTokenVerifier(engine)
