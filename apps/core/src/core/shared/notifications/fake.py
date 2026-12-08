"""Test double for the EmailSender port: records sent messages in memory."""

from __future__ import annotations

from core.shared.notifications.email import EmailMessage


class InMemoryEmailSender:
    def __init__(self) -> None:
        self.sent: list[EmailMessage] = []

    def send(self, message: EmailMessage) -> None:
        self.sent.append(message)
