"""Rules specific to the create-account use case."""

from __future__ import annotations

from core.modules.role.entity import Role

# The first user of a brand-new account is always its owner.
FOUNDING_ROLE: Role = Role.OWNER
