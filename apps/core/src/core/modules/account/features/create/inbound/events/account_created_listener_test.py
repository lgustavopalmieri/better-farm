from datetime import UTC, datetime

from core.modules.account.features.create.inbound.events.account_created_listener import (
    AccountCreatedListener,
)
from core.shared.event.handler import EventRecord
from core.shared.notifications.fake import InMemoryEmailSender


def test_listener_emails_the_owner_a_welcome_message():
    email = InMemoryEmailSender()

    AccountCreatedListener(email).handle(
        EventRecord(
            event_name="account.created",
            occurred_at=datetime(2026, 1, 1, tzinfo=UTC),
            payload={
                "account_id": "a",
                "owner_user_id": "u",
                "owner_email": "maria@farm.com",
                "owner_name": "Maria",
            },
        )
    )

    assert len(email.sent) == 1
    assert email.sent[0].to == "maria@farm.com"
    assert "Maria" in email.sent[0].body
