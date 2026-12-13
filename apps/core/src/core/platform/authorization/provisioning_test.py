from __future__ import annotations

from dataclasses import dataclass

from core.platform.authorization.provisioning import provision_authorization


@dataclass
class _Store:
    id: str
    name: str


@dataclass
class _Stores:
    stores: list[_Store]


@dataclass
class _ModelResponse:
    authorization_model_id: str


class _FakeClient:
    def __init__(self, existing: list[_Store] | None = None) -> None:
        self._stores = existing or []
        self.store_id: str | None = None
        self.models_written = 0

    def list_stores(self) -> _Stores:
        return _Stores(self._stores)

    def create_store(self, request: object) -> _Store:
        store = _Store(id="store-new", name=request.name)
        self._stores.append(store)
        return store

    def set_store_id(self, store_id: str) -> None:
        self.store_id = store_id

    def write_authorization_model(self, request: object) -> _ModelResponse:
        self.models_written += 1
        return _ModelResponse(authorization_model_id="model-1")


def test_creates_the_store_when_absent_and_returns_the_ids() -> None:
    client = _FakeClient()

    result = provision_authorization(client, store_name="better-farm")

    assert result.store_id == "store-new"
    assert result.model_id == "model-1"
    assert client.store_id == "store-new"
    assert client.models_written == 1


def test_reuses_an_existing_store_matched_by_name() -> None:
    client = _FakeClient([_Store(id="store-existing", name="better-farm")])

    result = provision_authorization(client, store_name="better-farm")

    assert result.store_id == "store-existing"
    assert client.models_written == 1
