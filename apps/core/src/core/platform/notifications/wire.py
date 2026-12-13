"""Composition for the EmailSender adapter: picks the adapter from configuration.

Default is the logging adapter (no external dependency, safe for tests/CI). Set
``EMAIL_SENDER=smtp`` to deliver through SMTP (dev: Mailpit on localhost:1025).
"""

from __future__ import annotations

from core.platform.config import email_sender, smtp_from, smtp_host, smtp_port
from core.platform.notifications.logging_email_sender import LoggingEmailSender
from core.platform.notifications.smtp_email_sender import SmtpEmailSender
from core.shared.notifications.email import EmailSender


def create_email_sender() -> EmailSender:
    if email_sender() == "smtp":
        return SmtpEmailSender(host=smtp_host(), port=smtp_port(), from_address=smtp_from())
    return LoggingEmailSender()
