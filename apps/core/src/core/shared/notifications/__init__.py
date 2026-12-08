"""Shared notification capability (email now; alerts/reminders later)."""

from core.shared.notifications.email import EmailMessage, EmailSender

__all__ = ["EmailMessage", "EmailSender"]
