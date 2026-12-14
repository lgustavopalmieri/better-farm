from __future__ import annotations

import pytest

from core.platform.identity.in_memory_identity_provisioner import (
    IdentityCredential,
    InMemoryAuthenticator,
    InMemoryIdentityProvisioner,
)
from core.shared.identity.authentication import Credentials
from core.shared.identity.errors import (
    IdentityEmailAlreadyExists,
    InvalidCredentials,
    InvalidRefreshToken,
)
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


def _seeded() -> tuple[dict[str, IdentityCredential], str]:
    store: dict[str, IdentityCredential] = {}
    subject = InMemoryIdentityProvisioner(store).provision_account_identity(_input()).subject
    return store, subject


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


def test_authenticate_returns_the_provisioned_subject_for_valid_credentials() -> None:
    store, subject = _seeded()
    session = InMemoryAuthenticator(store, {}).authenticate(
        Credentials(email="owner@farm.example", password="s3cret-pass")
    )
    assert session.subject == subject
    assert session.tokens.access_token
    assert session.tokens.token_type == "Bearer"


def test_authenticate_rejects_a_wrong_password() -> None:
    store, _ = _seeded()
    with pytest.raises(InvalidCredentials):
        InMemoryAuthenticator(store, {}).authenticate(
            Credentials(email="owner@farm.example", password="wrong")
        )


def test_authenticate_rejects_an_unknown_email() -> None:
    with pytest.raises(InvalidCredentials):
        InMemoryAuthenticator({}, {}).authenticate(
            Credentials(email="ghost@farm.example", password="x")
        )


def test_refresh_returns_a_new_session_for_a_known_token() -> None:
    store, subject = _seeded()
    authenticator = InMemoryAuthenticator(store, {})
    issued = authenticator.authenticate(
        Credentials(email="owner@farm.example", password="s3cret-pass")
    )
    refreshed = authenticator.refresh(issued.tokens.refresh_token)
    assert refreshed.subject == subject
    assert refreshed.tokens.access_token


def test_refresh_rejects_an_unknown_token() -> None:
    with pytest.raises(InvalidRefreshToken):
        InMemoryAuthenticator({}, {}).refresh("nope")


def test_sign_out_revokes_the_subjects_sessions() -> None:
    store, subject = _seeded()
    authenticator = InMemoryAuthenticator(store, {}, {})
    issued = authenticator.authenticate(
        Credentials(email="owner@farm.example", password="s3cret-pass")
    )

    authenticator.sign_out(subject)

    with pytest.raises(InvalidRefreshToken):
        authenticator.refresh(issued.tokens.refresh_token)
