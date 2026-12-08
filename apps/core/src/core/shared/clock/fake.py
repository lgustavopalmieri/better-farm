"""Test double for the Clock port: always returns a fixed moment."""

from __future__ import annotations

from datetime import datetime


class FixedClock:
    def __init__(self, moment: datetime) -> None:
        self._moment = moment

    def now(self) -> datetime:
        return self._moment
