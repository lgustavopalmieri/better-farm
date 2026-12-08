"""The API route registry: every module's routes, mounted by ``create_app``.

Adding a module = add its ``register`` here (the composition is explicit, in one place).
"""

from collections.abc import Callable

from fastapi import FastAPI

from core.platform.http.routes import account, health

RouteRegistrar = Callable[[FastAPI], None]

ALL: tuple[RouteRegistrar, ...] = (health.register, account.register)
