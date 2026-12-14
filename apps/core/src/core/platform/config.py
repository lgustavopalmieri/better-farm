"""Runtime configuration from the environment (12-factor)."""

from __future__ import annotations

import os

_DEFAULT_DATABASE_URL = "postgresql+psycopg://better_farm:better_farm@localhost:5432/better_farm"
_DEFAULT_OPENFGA_API_URL = "http://localhost:8080"
_DEFAULT_OPENFGA_STORE_NAME = "better-farm"
_DEFAULT_ACTIVATION_BASE_URL = "http://localhost:3000"
_DEFAULT_EMAIL_SENDER = "logging"
_DEFAULT_SMTP_HOST = "localhost"
_DEFAULT_SMTP_PORT = 1025
_DEFAULT_SMTP_FROM = "no-reply@better-farm.local"
_DEFAULT_AWS_REGION = "us-east-1"
_DEFAULT_AWS_ENDPOINT_URL = "http://localhost:4566"
_DEFAULT_SNS_EVENTS_TOPIC_ARN = "arn:aws:sns:us-east-1:000000000000:better-farm-events"
_DEFAULT_SQS_EVENTS_QUEUE_URL = (
    "http://localhost:4566/queue/us-east-1/000000000000/better-farm-events"
)


def database_url() -> str:
    return os.getenv("DATABASE_URL", _DEFAULT_DATABASE_URL)


def authorization_api_url() -> str:
    return os.getenv("OPENFGA_API_URL", _DEFAULT_OPENFGA_API_URL)


def authorization_store_name() -> str:
    return os.getenv("OPENFGA_STORE_NAME", _DEFAULT_OPENFGA_STORE_NAME)


def openfga_store_id() -> str:
    """Store id from provisioning (``core.provision_openfga``); pinned per environment, stable."""
    return os.getenv("OPENFGA_STORE_ID", "")


def activation_base_url() -> str:
    """Base URL of the web app that hosts the set-password page linked in the email."""
    return os.getenv("ACTIVATION_BASE_URL", _DEFAULT_ACTIVATION_BASE_URL)


def email_sender() -> str:
    """Which EmailSender adapter to build: ``logging`` (default) or ``smtp``."""
    return os.getenv("EMAIL_SENDER", _DEFAULT_EMAIL_SENDER)


def smtp_host() -> str:
    return os.getenv("SMTP_HOST", _DEFAULT_SMTP_HOST)


def smtp_port() -> int:
    return int(os.getenv("SMTP_PORT", str(_DEFAULT_SMTP_PORT)))


def smtp_from() -> str:
    return os.getenv("SMTP_FROM", _DEFAULT_SMTP_FROM)


def aws_region() -> str:
    return os.getenv("AWS_REGION", _DEFAULT_AWS_REGION)


def aws_endpoint_url() -> str | None:
    """Endpoint for AWS clients (dev: LocalStack). Empty uses real AWS."""
    return os.getenv("AWS_ENDPOINT_URL", _DEFAULT_AWS_ENDPOINT_URL) or None


def sns_events_topic_arn() -> str:
    return os.getenv("SNS_EVENTS_TOPIC_ARN", _DEFAULT_SNS_EVENTS_TOPIC_ARN)


def sqs_events_queue_url() -> str:
    return os.getenv("SQS_EVENTS_QUEUE_URL", _DEFAULT_SQS_EVENTS_QUEUE_URL)
def cookie_secure() -> bool:
    """Set the Secure flag on auth cookies (default true; dev over http sets false)."""
    return os.getenv("COOKIE_SECURE", "true").strip().lower() != "false"
def cookie_samesite() -> str:
    """SameSite policy for auth cookies: lax (default), strict, or none."""
    return os.getenv("COOKIE_SAMESITE", "lax").strip().lower()
def cookie_domain() -> str | None:
    """Domain for auth cookies; empty means host-only (no Domain attribute)."""
    return os.getenv("COOKIE_DOMAIN") or None
def refresh_cookie_max_age() -> int:
    """Seconds the refresh-token cookie persists (default 30 days)."""
    return int(os.getenv("REFRESH_COOKIE_MAX_AGE", str(30 * 24 * 3600)))
def refresh_cookie_path() -> str:
    """Path the browser scopes the refresh cookie to (default /refresh; set per env in prod)."""
    return os.getenv("REFRESH_COOKIE_PATH", "/refresh")
