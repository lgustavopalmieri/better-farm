"""Reacts to ``account.created``: emails the owner a welcome message.

First iteration: a welcome email. The activation token + set-password link (and IdP
provisioning) are the next slice; this listener will issue the token then. The handler is
idempotent-friendly — re-delivery just resends the welcome.
"""

from __future__ import annotations

from core.shared.event.handler import EventRecord
from core.shared.notifications.email import EmailMessage, EmailSender


class AccountCreatedListener:
    def __init__(self, email_sender: EmailSender) -> None:
        self._email_sender = email_sender

    def handle(self, event: EventRecord) -> None:
        owner_email = str(event.payload["owner_email"])
        owner_name = str(event.payload["owner_name"])
        body = f"Hi {owner_name}, your account has been created. Next you'll set your password."
        self._email_sender.send(
            EmailMessage(to=owner_email, subject="Welcome to better-farm", body=body)
        )
