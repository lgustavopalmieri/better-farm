"""activate-owner use case: the set-password step authorized by the emailed token.

The token selects the user (the form's email is only a confirmation that must match). The
flow writes to three systems, so it runs as a saga with compensation: provision the
identity-provider credential, grant the OpenFGA ``owner`` tuple, then commit the database
change (consume the token, mark the user active, bind the subject) last — the most reliable
and atomic step. If a later step fails, the earlier external writes are undone.
"""

from __future__ import annotations

from datetime import datetime

from core.modules.account.features.activate.application.interfaces import (
    ActivateOwnerContext,
    ActivateOwnerUnitOfWork,
    OwnerActivationView,
    StoredActivationToken,
)
from core.modules.account.features.activate.domain.errors import (
    ActivationEmailMismatch,
    ActivationTokenAlreadyUsed,
    ActivationTokenExpired,
    InvalidActivationToken,
    OwnerAlreadyActive,
    OwnerNotFound,
)
from core.modules.account.features.activate.domain.types import (
    ActivationRequest,
    ActivationResult,
)
from core.modules.user.entity import UserStatus
from core.shared.authorization import (
    ACCOUNT_RELATION_OWNER,
    AuthorizationProvider,
    AuthorizationTuple,
    account_ref,
    user_ref,
)
from core.shared.authorization.errors import AuthorizationError
from core.shared.clock import Clock
from core.shared.identity import AccountIdentityProvisioningInput, IdentityProvisioner
from core.shared.tokens import hash_token


class ActivateOwnerUsecase:
    def __init__(
        self,
        unit_of_work: ActivateOwnerUnitOfWork,
        *,
        identity_provisioner: IdentityProvisioner,
        authorization_provider: AuthorizationProvider,
        clock: Clock,
    ) -> None:
        self._unit_of_work = unit_of_work
        self._identity = identity_provisioner
        self._authorization = authorization_provider
        self._clock = clock

    def execute(self, request: ActivationRequest) -> ActivationResult:
        token_hash = hash_token(request.token)
        now = self._clock.now()

        with self._unit_of_work as ctx:
            stored = ctx.tokens.find_by_hash(token_hash)
            owner = self._validate(stored, request, now, ctx)

        provisioning = self._identity.provision_account_identity(
            AccountIdentityProvisioningInput(
                account_id=str(owner.account_id),
                user_id=str(owner.user_id),
                name=owner.name,
                email=owner.email,
                password=request.password,
            )
        )

        owner_relationship = AuthorizationTuple(
            user=user_ref(str(owner.user_id)),
            relation=ACCOUNT_RELATION_OWNER,
            object=account_ref(str(owner.account_id)),
        )
        try:
            self._authorization.write_relationships([owner_relationship])
        except AuthorizationError:
            self._identity.delete_account_identity(str(owner.account_id), str(owner.user_id))
            raise

        try:
            with self._unit_of_work as ctx:
                if not ctx.tokens.consume(stored.id, now):
                    raise ActivationTokenAlreadyUsed()
                ctx.owners.activate(owner.user_id, subject=provisioning.subject)
        except Exception:
            self._authorization.delete_relationships([owner_relationship])
            self._identity.delete_account_identity(str(owner.account_id), str(owner.user_id))
            raise

        return ActivationResult(
            account_id=str(owner.account_id),
            user_id=str(owner.user_id),
            email=owner.email,
            user_status=UserStatus.ACTIVE.value,
        )

    def _validate(
        self,
        stored: StoredActivationToken | None,
        request: ActivationRequest,
        now: datetime,
        ctx: ActivateOwnerContext,
    ) -> OwnerActivationView:
        if stored is None:
            raise InvalidActivationToken()
        if stored.consumed_at is not None:
            raise ActivationTokenAlreadyUsed()
        if stored.expires_at <= now:
            raise ActivationTokenExpired()
        owner = ctx.owners.find_owner_for_activation(stored.user_id)
        if owner is None:
            raise OwnerNotFound()
        if owner.status != UserStatus.PENDING_ACTIVATION.value:
            raise OwnerAlreadyActive()
        if request.email.strip().lower() != owner.email.lower():
            raise ActivationEmailMismatch()
        return owner
