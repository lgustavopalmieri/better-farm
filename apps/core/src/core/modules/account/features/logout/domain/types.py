"""Data contracts for the logout slice.

Logout takes no parameters beyond the authenticated caller (the identity carries the subject
to revoke), so the input is empty; the use case returns nothing — clearing the cookies is the
inbound adapter's job.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LogoutInput:
    pass
