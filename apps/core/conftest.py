"""Root pytest config: register the Testcontainers fixtures as a plugin so integration
tests can request ``db`` / ``postgres_engine`` by name."""

pytest_plugins = (
    "core.shared.tests.testcontainers.postgres",
    "core.shared.tests.testcontainers.openfga",
    "core.shared.tests.testcontainers.localstack",
)
