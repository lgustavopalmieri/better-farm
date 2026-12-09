"""Reacts to ``account.created``: issues the owner's activation token and emails the link.

The listener runs in the relay worker. It generates a single-use secret, stores only its
hash, and emails a welcome message with a button to the set-password page carrying the raw
token in the URL. At-least-once redelivery reissues (replacing the outstanding token), so
the most recent email always holds the working link.
"""

from __future__ import annotations

from uuid import UUID

from core.modules.account.features.activate.application.interfaces import (
    ActivationTokenIssuer,
)
from core.modules.account.features.activate.domain.tokens import issue_activation_token
from core.modules.user.entity import UserId
from core.shared.clock import Clock
from core.shared.event.handler import EventRecord
from core.shared.ids import IdGenerator
from core.shared.notifications.email import EmailMessage, EmailSender
from core.shared.tokens import TokenGenerator


class AccountCreatedListener:
    def __init__(
        self,
        *,
        token_issuer: ActivationTokenIssuer,
        token_generator: TokenGenerator,
        id_generator: IdGenerator,
        clock: Clock,
        email_sender: EmailSender,
        activation_base_url: str,
    ) -> None:
        self._token_issuer = token_issuer
        self._token_generator = token_generator
        self._id_generator = id_generator
        self._clock = clock
        self._email_sender = email_sender
        self._activation_base_url = activation_base_url.rstrip("/")

    def handle(self, event: EventRecord) -> None:
        owner_user_id = UserId(UUID(str(event.payload["owner_user_id"])))
        owner_email = str(event.payload["owner_email"])
        owner_name = str(event.payload["owner_name"])

        issued = issue_activation_token(
            owner_user_id,
            id_generator=self._id_generator,
            token_generator=self._token_generator,
            clock=self._clock,
        )
        self._token_issuer.issue(issued)

        link = f"{self._activation_base_url}/activate?token={issued.raw_token}"
        body = (
            f"Hi {owner_name}, welcome to better-farm. "
            f"Activate your account and set your password: {link}"
        )
        self._email_sender.send(
            EmailMessage(
                to=owner_email,
                subject="Welcome to better-farm — activate your account",
                body=body,
            )
        )
