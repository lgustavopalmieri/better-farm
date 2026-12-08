"""ASGI entry point (``core.main:app``). Composition root for the HTTP process: build the
engine and mount the registered routes. The engine is lazy — no connection until a request
needs it — so the app imports fine without a database running.
"""

from __future__ import annotations

from core.platform.config import database_url
from core.platform.database.postgres.engine import create_db_engine
from core.platform.http.app import create_app
from core.platform.http.routes import ALL as ROUTES

app = create_app(create_db_engine(database_url()), routers=ROUTES)
