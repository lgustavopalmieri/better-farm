"""Admin process: provision the OpenFGA store + authorization model.

``python -m core.provision_openfga`` — run once per environment (like ``alembic upgrade
head``), NOT per pod: it resolves/creates the store and publishes the current model version,
then prints ``OPENFGA_STORE_ID`` to pin in that environment's config (stable per environment).
Pods use the store's latest model, so the model_id is only logged, not pinned. Same command
in every environment — only the injected config differs.
"""

from __future__ import annotations

import logging
import os

from core.platform.authorization.authorization_model import MODEL_VERSION
from core.platform.authorization.wire import provision_openfga_authorization
from core.platform.config import authorization_api_url, authorization_store_name

_logger = logging.getLogger("core.authorization")


def main() -> None:
    logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO").upper())
    provisioning = provision_openfga_authorization(
        api_url=authorization_api_url(), store_name=authorization_store_name()
    )
    _logger.info(
        "provisioned authorization model version %s (model_id=%s)",
        MODEL_VERSION,
        provisioning.model_id,
    )
    print(f"OPENFGA_STORE_ID={provisioning.store_id}")


if __name__ == "__main__":
    main()
