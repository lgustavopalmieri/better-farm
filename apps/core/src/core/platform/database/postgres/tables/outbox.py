"""The transactional outbox table — service-wide infrastructure (schema ``platform``, ADR-0005)."""

from __future__ import annotations

from sqlalchemy import Column, DateTime, Index, String, Table, func
from sqlalchemy.dialects.postgresql import JSONB, UUID

from core.platform.database.postgres.metadata import PLATFORM_SCHEMA, metadata

outbox = Table(
    "outbox",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True),
    Column("event_name", String(128), nullable=False),
    Column("occurred_at", DateTime(timezone=True), nullable=False),
    Column("payload", JSONB, nullable=False),
    Column("created_at", DateTime(timezone=True), nullable=False, server_default=func.now()),
    Column("published_at", DateTime(timezone=True)),
    # Performance: the relay polls unpublished rows oldest-first.
    Index("ix_outbox_published_at", "published_at"),
    schema=PLATFORM_SCHEMA,
)
