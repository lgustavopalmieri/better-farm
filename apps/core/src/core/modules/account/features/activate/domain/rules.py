"""Rules specific to the activation (set-password) use case."""

from __future__ import annotations

from datetime import timedelta

# How long an emailed activation token stays valid after it is issued.
ACTIVATION_TOKEN_TTL = timedelta(hours=24)

# Minimum password length enforced at the inbound schema (422). The identity provider is the
# system of record for the password; this is a first, friendly guard.
PASSWORD_MIN_LENGTH = 10
PASSWORD_MAX_LENGTH = 128
