from __future__ import annotations

from datetime import UTC, datetime
from uuid import uuid4

from core.modules.account.features.activate.domain.types import IssuedActivationToken
from core.modules.account.features.activate.inbound.events.account_created_listener import (
    AccountCreatedListener,
)
from core.shared.clock.fake import FixedClock
from core.shared.event.handler import EventRecord
from core.shared.ids.fake import SequentialIdGenerator
from core.shared.notifications.fake import InMemoryEmailSender
from core.shared.tokens.fake import SequentialTokenGenerator

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


class _RecordingIssuer:
    def __init__(self) -> None:
        self.issued: list[IssuedActivationToken] = []

    def issue(self, issued: IssuedActivationToken) -> None:
        self.issued.append(issued)


def _listener(issuer: _RecordingIssuer, email: InMemoryEmailSender) -> AccountCreatedListener:
    return AccountCreatedListener(
        token_issuer=issuer,
        token_generator=SequentialTokenGenerator(),
        id_generator=SequentialIdGenerator(),
        clock=FixedClock(NOW),
        email_sender=email,
        activation_base_url="https://app.example/",
    )


def _event(owner_user_id: str) -> EventRecord:
    return EventRecord(
        event_name="account.created",
        occurred_at=NOW,
        payload={
            "account_id": str(uuid4()),
            "owner_user_id": owner_user_id,
            "owner_email": "maria@farm.com",
            "owner_name": "Maria",
        },
    )


def test_listener_issues_a_token_bound_to_the_owner() -> None:
    issuer, email = _RecordingIssuer(), InMemoryEmailSender()
    owner_id = uuid4()

    _listener(issuer, email).handle(_event(str(owner_id)))

    assert len(issuer.issued) == 1
    assert str(issuer.issued[0].user_id) == str(owner_id)


def test_listener_emails_a_link_carrying_the_raw_token() -> None:
    issuer, email = _RecordingIssuer(), InMemoryEmailSender()

    _listener(issuer, email).handle(_event(str(uuid4())))

    assert len(email.sent) == 1
    message = email.sent[0]
    assert message.to == "maria@farm.com"
    assert "Maria" in message.body
    raw_token = issuer.issued[0].raw_token
    assert f"https://app.example/activate?token={raw_token}" in message.body
