"""ASGI entry point (``core.main:app``). Composition root for the HTTP process: build the
engine, the OpenFGA authorization provider, and the identity provisioner, then mount the
registered routes. The engine and the OpenFGA client are lazy — no connection until a
request or startup needs them — so the app imports fine without a database or OpenFGA
running; the authorization model is published on startup via the app lifespan.
"""

from __future__ import annotations

from core.platform.authorization.wire import create_openfga_authorization_provider
from core.platform.config import (
    authorization_api_url,
    authorization_store_name,
    database_url,
)
from core.platform.database.postgres.engine import create_db_engine
from core.platform.http.app import create_app
from core.platform.http.routes import ALL as ROUTES
from core.platform.identity.wire import create_identity_provisioner

app = create_app(
    create_db_engine(database_url()),
    routers=ROUTES,
    authorization_provider=create_openfga_authorization_provider(
        api_url=authorization_api_url(), store_name=authorization_store_name()
    ),
    identity_provisioner=create_identity_provisioner(),
)
