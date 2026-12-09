"""Composition for the identity provider adapter."""

from __future__ import annotations

from core.platform.identity.in_memory_identity_provisioner import (
    InMemoryIdentityProvisioner,
)


def create_identity_provisioner() -> InMemoryIdentityProvisioner:
    """The in-memory stand-in, bound to the shared process-level credential store."""
    return InMemoryIdentityProvisioner()
