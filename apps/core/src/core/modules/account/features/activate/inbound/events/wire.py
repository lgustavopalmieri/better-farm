"""Dependency wiring for the account-created listener that issues activation tokens.

Runs in the relay worker, so it binds to the worker's engine and the real adapters: a
cryptographic token generator, UUID ids, the system clock, and the email sender.
"""

from __future__ import annotations

from sqlalchemy import Engine

from core.modules.account.features.activate.inbound.events.account_created_listener import (
    AccountCreatedListener,
)
from core.modules.account.features.activate.outbound.postgres.token_issuer import (
    SqlAlchemyActivationTokenIssuer,
)
from core.platform.config import activation_base_url
from core.platform.notifications.logging_email_sender import LoggingEmailSender
from core.shared.clock.system import SystemClock
from core.shared.ids.uuid_generator import UuidGenerator
from core.shared.tokens.secrets_generator import SecretTokenGenerator


def make_account_created_listener(engine: Engine) -> AccountCreatedListener:
    return AccountCreatedListener(
        token_issuer=SqlAlchemyActivationTokenIssuer(engine),
        token_generator=SecretTokenGenerator(),
        id_generator=UuidGenerator(),
        clock=SystemClock(),
        email_sender=LoggingEmailSender(),
        activation_base_url=activation_base_url(),
    )
