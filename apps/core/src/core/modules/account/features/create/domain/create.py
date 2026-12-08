"""Pure domain logic of create-account: validate the input and build the account, its
owner user, the owner membership, and the ``account.created`` event. No I/O — the use
case handles uniqueness, persistence, and publishing.
"""

from __future__ import annotations

from core.modules.account.entity import ACCOUNT_NAME_MAX_LEN, Account, AccountId, AccountStatus
from core.modules.account.features.create.domain import rules
from core.modules.account.features.create.domain.errors import (
    AccountNameRequiredError,
    AccountNameTooLongError,
    OwnerEmailRequiredError,
    OwnerNameRequiredError,
    OwnerNameTooLongError,
)
from core.modules.account.features.create.domain.events import make_account_created
from core.modules.account.features.create.domain.types import (
    AccountRegistration,
    CreateAccountInput,
)
from core.modules.membership.entity import Membership, MembershipId, MembershipStatus
from core.modules.user.entity import USER_NAME_MAX_LEN, User, UserId, UserStatus
from core.shared.clock import Clock
from core.shared.ids import IdGenerator
from core.shared.value_objects.email import Email


def register_account(
    data: CreateAccountInput,
    *,
    id_generator: IdGenerator,
    clock: Clock,
) -> AccountRegistration:
    account_name = _validate_account_name(data.account_name)
    owner_name = _validate_owner_name(data.owner_name)
    owner_email = _validate_owner_email(data.owner_email)

    now = clock.now()

    account = Account(
        id=AccountId(id_generator.generate()),
        name=account_name,
        status=AccountStatus.ACTIVE,
        created_at=now,
    )
    owner = User(
        id=UserId(id_generator.generate()),
        email=owner_email,
        name=owner_name,
        status=UserStatus.PENDING_ACTIVATION,
        created_at=now,
    )
    membership = Membership(
        id=MembershipId(id_generator.generate()),
        account_id=account.id,
        user_id=owner.id,
        role=rules.FOUNDING_ROLE,
        status=MembershipStatus.ACTIVE,
        created_at=now,
    )
    event = make_account_created(
        account_id=account.id,
        owner_user_id=owner.id,
        owner_email=owner_email.value,
        owner_name=owner.name,
        occurred_at=now,
    )

    return AccountRegistration(
        account=account,
        owner=owner,
        membership=membership,
        events=(event,),
    )


def _validate_account_name(raw: str) -> str:
    name = (raw or "").strip()
    if not name:
        raise AccountNameRequiredError()
    if len(name) > ACCOUNT_NAME_MAX_LEN:
        raise AccountNameTooLongError(ACCOUNT_NAME_MAX_LEN)
    return name


def _validate_owner_name(raw: str) -> str:
    name = (raw or "").strip()
    if not name:
        raise OwnerNameRequiredError()
    if len(name) > USER_NAME_MAX_LEN:
        raise OwnerNameTooLongError(USER_NAME_MAX_LEN)
    return name


def _validate_owner_email(raw: str) -> Email:
    value = (raw or "").strip()
    if not value:
        raise OwnerEmailRequiredError()
    return Email.parse(value)  # raises InvalidEmailError on bad format/length
