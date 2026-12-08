"""create-account use case: orchestrate the contracts.

Builds the domain result (pure), then in one transaction checks email uniqueness, persists
the account + owner + membership, and appends ``account.created`` to the outbox — so the
state change and the event commit atomically (ADR-0005). Provisioning the owner's IdP
credential and writing the OpenFGA owner tuple are reactions to ``account.created`` in
listeners, kept off this transaction to avoid a dual-write. create-account is a public
bootstrap, so there is no authorization check here.
"""

from __future__ import annotations

from core.modules.account.features.create.application.interfaces import CreateAccountUnitOfWork
from core.modules.account.features.create.domain.create import register_account
from core.modules.account.features.create.domain.errors import EmailAlreadyRegistered
from core.modules.account.features.create.domain.types import (
    AccountRegistration,
    CreateAccountInput,
    CreateAccountOutput,
)
from core.shared.clock import Clock
from core.shared.ids import IdGenerator


class CreateAccountUsecase:
    def __init__(
        self,
        unit_of_work: CreateAccountUnitOfWork,
        *,
        id_generator: IdGenerator,
        clock: Clock,
    ) -> None:
        self._unit_of_work = unit_of_work
        self._id_generator = id_generator
        self._clock = clock

    def execute(self, data: CreateAccountInput) -> CreateAccountOutput:
        registration = register_account(
            data,
            id_generator=self._id_generator,
            clock=self._clock,
        )

        with self._unit_of_work as ctx:
            if ctx.users.email_exists(registration.owner.email):
                raise EmailAlreadyRegistered(registration.owner.email.value)
            ctx.accounts.add(registration.account)
            ctx.users.add(registration.owner)
            ctx.memberships.add(registration.membership)
            for event in registration.events:
                ctx.outbox.add(event)

        return _to_output(registration)


def _to_output(registration: AccountRegistration) -> CreateAccountOutput:
    return CreateAccountOutput(
        account_id=registration.account.id,
        owner_user_id=registration.owner.id,
        owner_email=registration.owner.email.value,
        account_status=registration.account.status.value,
        owner_status=registration.owner.status.value,
    )
