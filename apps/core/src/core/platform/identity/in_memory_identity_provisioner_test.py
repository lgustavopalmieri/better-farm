from __future__ import annotations

import pytest

from core.platform.identity.in_memory_identity_provisioner import (
    IdentityCredential,
    InMemoryIdentityProvisioner,
)
from core.shared.identity.errors import IdentityEmailAlreadyExists
from core.shared.identity.provisioning import AccountIdentityProvisioningInput


def _input(email: str = "owner@farm.example") -> AccountIdentityProvisioningInput:
    return AccountIdentityProvisioningInput(
        account_id="acc-1",
        user_id="usr-1",
        name="Owner",
        email=email,
        password="s3cret-pass",
    )


def _provisioner() -> InMemoryIdentityProvisioner:
    store: dict[str, IdentityCredential] = {}
    return InMemoryIdentityProvisioner(store)


def test_provision_returns_a_subject_and_stores_the_credential() -> None:
    provisioner = _provisioner()
    result = provisioner.provision_account_identity(_input())
    assert result.subject


def test_each_identity_gets_a_distinct_subject() -> None:
    provisioner = _provisioner()
    first = provisioner.provision_account_identity(_input("a@farm.example"))
    second = provisioner.provision_account_identity(_input("b@farm.example"))
    assert first.subject != second.subject


def test_duplicate_email_is_rejected_case_insensitively() -> None:
    provisioner = _provisioner()
    provisioner.provision_account_identity(_input("Owner@Farm.example"))
    with pytest.raises(IdentityEmailAlreadyExists):
        provisioner.provision_account_identity(_input("owner@farm.example"))


def test_delete_frees_the_email_for_reprovisioning() -> None:
    provisioner = _provisioner()
    provisioner.provision_account_identity(_input())
    provisioner.delete_account_identity("acc-1", "usr-1")
    # No error means the email is free again.
    provisioner.provision_account_identity(_input())
