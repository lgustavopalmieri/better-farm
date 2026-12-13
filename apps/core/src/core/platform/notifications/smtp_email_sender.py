"""SMTP EmailSender adapter: delivers a plain-text message through an SMTP server.

Builds a text MIME message and sends it over a short-lived SMTP connection (dev: Mailpit on
localhost:1025). The connection factory is injected so unit tests substitute a fake
transport; the default opens a plain ``smtplib.SMTP`` connection.
"""

from __future__ import annotations

import smtplib
from collections.abc import Callable
from email.message import EmailMessage as MimeMessage

from core.shared.notifications.email import EmailMessage

SmtpConnectionFactory = Callable[[], smtplib.SMTP]


class SmtpEmailSender:
    def __init__(
        self,
        *,
        host: str,
        port: int,
        from_address: str,
        connection_factory: SmtpConnectionFactory | None = None,
    ) -> None:
        self._from_address = from_address
        self._connection_factory = connection_factory or (lambda: smtplib.SMTP(host, port))

    def send(self, message: EmailMessage) -> None:
        mime = MimeMessage()
        mime["From"] = self._from_address
        mime["To"] = message.to
        mime["Subject"] = message.subject
        mime.set_content(message.body)
        with self._connection_factory() as smtp:
            smtp.send_message(mime)
