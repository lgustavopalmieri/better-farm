import pytest

from core.shared.value_objects.email import Email, InvalidEmailError


def test_email_normalizes_to_trimmed_lowercase():
    assert Email.parse("  Maria@Farm.COM ").value == "maria@farm.com"


def test_email_rejects_malformed_values():
    for bad in ["not-an-email", "a@b", "@b.com", "a@.com", "a b@c.com", ""]:
        with pytest.raises(InvalidEmailError):
            Email.parse(bad)
