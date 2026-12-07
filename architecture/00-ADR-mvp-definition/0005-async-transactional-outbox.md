# ADR-0005 — Async via transactional outbox + broker; the "outbox with LLMs" pattern

- **Status:** Accepted
- **Date:** 2025-12
- **Relates to:** ADR-0006 (Postgres), ADR-0002 (cross-service events); `NFR-4` (decoupled ingestion), `NFR-5` (async integrations), `NFR-6` (idempotency), `NFR-9` (AI cost), `NFR-19` (latency), `NFR-15` (marketplace seam)

## Context

The interactive journey has a tight latency budget (`NFR-19`: p95 ≤ ~5 s, first token ≤ ~2 s), but some work is heavy and must not block the user: plan generation, climate fetches, image triage, sensor ingestion, RAG indexing, eval runs. Cross-service events (Go ↔ Python) and the future marketplace also need a reliable bus. Reliability requires solving the dual-write problem — a state change and its event/job must commit atomically.

A tempting but wrong idea is to make the LLM call itself transactional. A 30-second, non-deterministic LLM call must **never** sit inside a database transaction.

## Decision

- **Split synchronous from asynchronous.** The agent conversation and the feasibility verdict are **synchronous and streamed** (SSE). Heavy work runs as **async jobs**.
- **Transactional outbox.** In the same DB transaction that persists a state change, write a row to an **outbox** table (the event or the job intent). A **relay** reads the outbox and publishes to the broker. This guarantees at-least-once dispatch: if the state committed, the job/event will be delivered.
- **Broker behind a port.** Use **SNS/SQS or EventBridge** (AWS-managed) as the broker; keep it behind a port so Kafka is a later swap if throughput ever demands it. Intra-monolith events may stay in-process; cross-service and durable integration events go through the broker.
- **The "outbox with LLMs" pattern.** The outbox dispatches a **command/job** (e.g., `GeneratePlanRequested`) carrying an **idempotency key**. A **worker** consumes it and *then* orchestrates the LLM + tools + calculations — outside any transaction. The worker writes the result and emits a result event (`PlanGenerated`) via the outbox again. The UI is notified by SSE/WebSocket (or polls).
  - The outbox makes the **trigger** reliable and idempotent; it does not make the LLM call transactional.
  - The idempotency key means a retried job never produces a duplicate plan or double-charges tokens (ties `NFR-6` and `NFR-9`).

## Consequences

**Positive**
- The interactive path stays fast; a telemetry burst or a slow model never degrades the journey (`NFR-4`).
- Exactly-once *effect* on retry via the idempotency key.
- The event contract is the same seam the marketplace and future microservices attach to.

**Negative / cost**
- A relay to run and monitor, and eventual-consistency semantics the UI must handle (show "working…", then notify).
- Outbox table growth needs periodic pruning.

## How it stays swappable

The broker is behind a port; SNS/SQS → Kafka is an adapter change. The outbox lives in each service's own Postgres, so it moves with the service when a context is extracted.
