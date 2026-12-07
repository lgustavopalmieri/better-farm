# ADR-0002 — Polyglot: Python for AI contexts, Go for throughput contexts

- **Status:** Accepted
- **Date:** 2025-12
- **Relates to:** ADR-0001, ADR-0007; `NFR-4/6` (decoupled, idempotent ingestion), `NFR-15` (marketplace seam)

## Context

The AI-heavy contexts (agent orchestration, RAG, feasibility, planning, triage) are best served by the Python ecosystem — the agent and evaluation frameworks are Python (see ADR-0007). The throughput contexts (sensor ingestion, real-time KPIs, the future marketplace) need concurrency and low latency and use no LLM. The operator wants Go for the latter and values demonstrating a clean polyglot architecture.

Polyglot is cheap only when the language boundary coincides with a bounded-context boundary and contexts share **no code**, only **contracts**.

## Decision

Split by language on context boundaries:

- **Python (FastAPI) modular monolith** — Conversation, Coverage, Advisory, Planning, Knowledge, Plant Health, Farm, Cycle, Identity, Audit, Evaluation.
- **Go services** — Monitoring/Telemetry (MQTT ingestion, threshold evaluation, alerts), Real-time KPIs (projections/read models). **Marketplace** is a later Go service that only consumes events; the MVP just emits them.

Integration is **by contract only**:
- A shared `contracts/` directory holds event schemas (CloudEvents envelope + JSON Schema or protobuf), service API specs (OpenAPI), and the OpenFGA authorization model.
- No shared code library between Python and Go. Shared-kernel concepts (TenantId, units, provenance, version) are defined by the contract and kept minimal.
- OpenTelemetry runs in both; trace context is propagated through event metadata so a journey is traceable across languages.

## Consequences

**Positive**
- Each language does what it is best at; the agent frameworks (Python) and high-concurrency ingestion (Go) never compromise each other.
- The Go contexts are separate deployables from birth, so they are "already extracted."
- The polyglot split *reinforces* centralized authorization (ADR-0004): authz is not reimplemented per language.

**Negative / cost (budget these into Slice 0)**
- A contracts repo to maintain as the single source of truth for both languages.
- Cross-language distributed tracing setup (OTel in Go + Python).
- Two CI pipelines and two container images.
- Minor shared-kernel duplication across languages.

## How it stays swappable

Because integration is contract-only, a Go context can be rewritten, replaced, or merged back without touching Python callers, and vice versa. The marketplace proves it: it attaches to the existing event seam with zero MVP change.
