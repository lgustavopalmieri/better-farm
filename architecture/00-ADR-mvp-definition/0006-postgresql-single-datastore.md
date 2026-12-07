# ADR-0006 — Single PostgreSQL (pgvector + outbox + RLS + schema-per-context)

- **Status:** Accepted
- **Date:** 2025-12
- **Relates to:** ADR-0001 (schema-per-context), ADR-0005 (outbox); `NFR-1` (tenant isolation), `NFR-3` (audit)

## Context

The candidate palette listed PostgreSQL, MongoDB "where it fits", Redis, and a separate vector store. For MVP scale and a solo builder, every additional datastore is operational surface and another consistency boundary. The product needs relational data, some document-shaped data (structured plans, cycle memory), vector retrieval for RAG, a durable outbox, and strong tenant isolation enforced at the data layer.

## Decision

- **One PostgreSQL** (Amazon RDS) is the primary store for the Python monolith:
  - relational data;
  - **`JSONB`** for document-shaped data — no MongoDB;
  - **pgvector** for RAG embeddings — no separate vector store;
  - the **outbox** table (ADR-0005);
  - **Row-Level Security (RLS)** keyed on a `tenant_id` session variable to enforce tenant isolation at the data layer, not just the UI (`NFR-1`).
- **Schema-per-context**: each bounded context owns its schema; no cross-schema reads (ADR-0001). This is the physical form of module boundaries and the pre-cut line for extraction.
- The **Go monitoring service owns its own readings store** (its own schema or database), since it is a separate deployable.
- **Redis** is added only if a concrete need appears (caching, SSE fan-out, rate limiting) — not by default.

## Consequences

**Positive**
- One engine to run, back up, and reason about; one transactional boundary for the outbox pattern.
- pgvector keeps provenance, version, and embeddings together in SQL — exactly what the versioning/audit requirements want.
- RLS gives the strongest "enforced at the data layer" story for the cross-tenant fitness test (`NFR-1`).

**Negative / cost**
- Postgres JSONB and pgvector are "good enough", not best-in-class document/vector engines. Accepted for MVP scale; both can be externalized later behind the existing repository ports.
- RLS adds query-time discipline (every connection must set the tenant context).

## How it stays swappable

Repositories are ports (ADR-0001). A context that outgrows Postgres JSONB or pgvector can move to a dedicated engine behind the same repository interface. Schema-per-context means moving a context's schema to its own database is a migration, not a redesign.
