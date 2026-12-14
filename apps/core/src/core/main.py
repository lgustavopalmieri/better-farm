"""ASGI entry point (``core.main:app``). Composition root for the HTTP process: build the
engine, the OpenFGA authorization provider (pinned to the environment's store; it uses the
store's current model), the identity provisioner, the authenticator, and the token verifier,
then mount the registered routes. HTTP-protocol policy (the cookie policy) is assembled by the
HTTP bootstrap (``platform/http/wire``). The engine and the OpenFGA client are lazy — no
connection until a request needs them — so the app imports fine without a database or OpenFGA
running. The store and model are created by provisioning (``core.provision_openfga``).
"""

from __future__ import annotations

from core.platform.authorization.wire import create_openfga_authorization_provider
from core.platform.config import (
    authorization_api_url,
    database_url,
    openfga_store_id,
)
from core.platform.database.postgres.engine import create_db_engine
from core.platform.http.app import create_app
from core.platform.http.routes import ALL as ROUTES
from core.platform.http.wire import create_cookie_policy
from core.platform.identity.wire import (
    create_authenticator,
    create_identity_provisioner,
    create_token_verifier,
)

engine = create_db_engine(database_url())

app = create_app(
    engine,
    routers=ROUTES,
    authorization_provider=create_openfga_authorization_provider(
        api_url=authorization_api_url(),
        store_id=openfga_store_id(),
    ),
    identity_provisioner=create_identity_provisioner(),
    authenticator=create_authenticator(),
    token_verifier=create_token_verifier(engine),
    cookie_policy=create_cookie_policy(),
)
