"""Role — the three MVP roles. A role is a property of a membership, not of a user."""

from __future__ import annotations

from enum import Enum


class Role(str, Enum):
    OWNER = "owner"
    FAMILY_MEMBER = "family_member"
    TECHNICAL_COLLABORATOR = "technical_collaborator"
