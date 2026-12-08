"""The shared domain-event base: a past-tense fact plus when it happened.

Concrete events extend this and add their own flat fields (see a feature's ``events.py``).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, kw_only=True)
class DomainEvent:
    event_name: str
    occurred_at: datetime
