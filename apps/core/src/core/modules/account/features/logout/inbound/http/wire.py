"""Dependency wiring for the /logout HTTP adapter."""

from __future__ import annotations

from fastapi import Request

from core.modules.account.features.logout.application.usecase import LogoutUsecase
from core.shared.identity import Authenticator


def provide_logout_usecase(request: Request) -> LogoutUsecase:
    authenticator: Authenticator = request.app.state.authenticator
    return LogoutUsecase(authenticator)
