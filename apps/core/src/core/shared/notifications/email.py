"""The shared email-sending port. The adapter (SMTP, log, ...) lives in platform.

This is the start of the shared notification capability: event-driven and reused later
for alerts, reminders, and so on.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class EmailMessage:
    to: str
    subject: str
    body: str


class EmailSender(Protocol):
    def send(self, message: EmailMessage) -> None: ...
