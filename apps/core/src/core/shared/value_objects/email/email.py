"""Email — a shared, self-validating value object (not an entity)."""

from __future__ import annotations

import re
from dataclasses import dataclass

from core.shared.value_objects.email.errors import InvalidEmailError

EMAIL_MAX_LEN = 254

# Permissive on purpose: one ``@`` with a dotted domain. Deliverability is proven by the
# activation email, not by a stricter regex.
_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@dataclass(frozen=True)
class Email:
    """Normalized to trimmed lowercase; cannot hold an invalid value."""

    value: str

    @classmethod
    def parse(cls, raw: str) -> Email:
        normalized = (raw or "").strip().lower()
        if len(normalized) > EMAIL_MAX_LEN:
            raise InvalidEmailError(f"must be at most {EMAIL_MAX_LEN} characters")
        if not _EMAIL_RE.match(normalized):
            raise InvalidEmailError("is not a valid email address")
        return cls(normalized)

    def __str__(self) -> str:
        return self.value
