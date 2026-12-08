"""Dev EmailSender adapter: logs the message instead of sending it (SMTP comes later)."""

from __future__ import annotations

import logging

from core.shared.notifications.email import EmailMessage

_logger = logging.getLogger("core.email")


class LoggingEmailSender:
    def send(self, message: EmailMessage) -> None:
        _logger.info("email -> %s | %s", message.to, message.subject)
