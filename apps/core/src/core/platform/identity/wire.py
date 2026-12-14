"""Composition for the identity provider adapters (provisioning and authentication)."""

from __future__ import annotations

from core.platform.identity.in_memory_identity_provisioner import (
    InMemoryAuthenticator,
    InMemoryIdentityProvisioner,
)


def create_identity_provisioner() -> InMemoryIdentityProvisioner:
    """The in-memory stand-in, bound to the shared process-level credential store."""
    return InMemoryIdentityProvisioner()


def create_authenticator() -> InMemoryAuthenticator:
    """The in-memory stand-in authenticator, bound to the same shared credential store."""
    return InMemoryAuthenticator()
