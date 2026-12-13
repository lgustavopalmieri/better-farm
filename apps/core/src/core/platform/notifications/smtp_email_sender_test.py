from __future__ import annotations

from email.message import EmailMessage as MimeMessage

from core.platform.notifications.smtp_email_sender import SmtpEmailSender
from core.shared.notifications.email import EmailMessage


class _FakeSmtp:
    def __init__(self, outbox: list[MimeMessage]) -> None:
        self._outbox = outbox

    def __enter__(self) -> _FakeSmtp:
        return self

    def __exit__(self, *exc: object) -> bool:
        return False

    def send_message(self, message: MimeMessage) -> None:
        self._outbox.append(message)


def test_builds_and_sends_a_plain_text_message_with_the_configured_sender() -> None:
    sent: list[MimeMessage] = []
    sender = SmtpEmailSender(
        host="mailhost",
        port=1025,
        from_address="no-reply@better-farm.local",
        connection_factory=lambda: _FakeSmtp(sent),
    )

    sender.send(EmailMessage(to="owner@example.com", subject="Welcome", body="activate: link"))

    assert len(sent) == 1
    message = sent[0]
    assert message["From"] == "no-reply@better-farm.local"
    assert message["To"] == "owner@example.com"
    assert message["Subject"] == "Welcome"
    assert message.get_content_type() == "text/plain"
    assert message.get_content().strip() == "activate: link"
