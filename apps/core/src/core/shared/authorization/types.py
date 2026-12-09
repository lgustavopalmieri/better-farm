"""Authorization tuples — the relationship vocabulary of the policy decision point.

A tuple binds a ``user`` to a ``relation`` on an ``object`` (OpenFGA's model). The same
shape expresses both what we write (grants) and what we check (questions).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AuthorizationTuple:
    user: str
    relation: str
    object: str
