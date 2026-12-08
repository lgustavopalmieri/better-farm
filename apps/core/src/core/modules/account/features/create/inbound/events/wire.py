"""Dependency wiring for the account-created listener (dev: logs the email)."""

from __future__ import annotations

from core.modules.account.features.create.inbound.events.account_created_listener import (
    AccountCreatedListener,
)
from core.platform.notifications.logging_email_sender import LoggingEmailSender


def make_account_created_listener() -> AccountCreatedListener:
    return AccountCreatedListener(LoggingEmailSender())
