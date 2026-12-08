"""ASGI entry point (``core.main:app``). Composition root: build the engine and register
the modules. The engine is created lazily — no DB connection is opened until a request
needs it — so the app imports fine without a database running.
"""

from __future__ import annotations

from core.modules.account import http as account_http
from core.platform.config import database_url
from core.platform.database.postgres.engine import create_db_engine
from core.platform.http.app import create_app

app = create_app(create_db_engine(database_url()), modules=[account_http.register])
