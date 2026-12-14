"""Data contracts for the /me slice: the caller's profile and the accounts they belong to.

A user may belong to several accounts, so the view carries a list of memberships (the account
and the role in it) — the UI's source for the account picker and per-account rendering.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class MeInput:
    pass


@dataclass(frozen=True)
class AccountMembership:
    account_id: str
    account_name: str
    role: str


@dataclass(frozen=True)
class MeView:
    user_id: str
    email: str
    name: str
    memberships: tuple[AccountMembership, ...]
