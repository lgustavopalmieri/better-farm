"""HTTP response mapper for GET /me: builds the success envelope from the view."""

from __future__ import annotations

from fastapi.responses import JSONResponse

from core.modules.account.features.me.domain.types import MeView
from core.modules.account.features.me.inbound.http.schema import (
    AccountMembershipResponse,
    MeResponse,
)
from core.shared.http import ok


def success(view: MeView) -> JSONResponse:
    body = MeResponse(
        user_id=view.user_id,
        email=view.email,
        name=view.name,
        memberships=[
            AccountMembershipResponse(
                account_id=m.account_id, account_name=m.account_name, role=m.role
            )
            for m in view.memberships
        ],
    )
    return ok(body, status=200)
