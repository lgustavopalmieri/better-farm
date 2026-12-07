# ADR-0011 — Local dev/test environment: Docker Compose + Testcontainers

- **Status:** Accepted
- **Date:** 2025-12
- **Relates to:** ADR-0002 (polyglot), ADR-0004 (fake PDP for unit tests), ADR-0005 (broker), ADR-0006 (Postgres/RLS), ADR-0008 (prod parity), ADR-0010 (monorepo); `NFR-1` (RLS), `NFR-11`/`FR-14` (eval gate), `NFR-12/13` (adapters/mocks)

## Context

The stack depends on several backing services — PostgreSQL (with pgvector and RLS), OpenFGA (with its own store), an MQTT broker, AWS messaging (SNS/SQS/EventBridge), and Cognito. Unit tests use in-memory fakes (ADR-0004), which validate *our* logic but not the **real tool contracts**: RLS policies, the OpenFGA ReBAC model and its tuples, outbox/broker semantics, MQTT ingestion. A solo builder needs a one-command local stack and deterministic integration tests that behave like production, in **both** Python and Go.

## Decision

- **Local development runs on Docker Compose.** One `docker compose up` brings up the full local stack: Postgres (pgvector + RLS), OpenFGA + its Postgres, **Mosquitto** (MQTT), **LocalStack** (SNS/SQS/EventBridge, Secrets Manager), and a **local OIDC** for authentication. Services use the **same images / major versions as production** for parity (ADR-0008).
- **Integration tests always use Testcontainers.** Any test that exercises a real tool (DB, OpenFGA, broker, MQTT) spins an **ephemeral, isolated container** per suite and tears it down afterward — no shared long-running instance, and no mock *of the tool*. Testcontainers is used in both languages (`testcontainers-python`, `testcontainers-go`), so each service owns its own integration tests.
- **Test layering:**
  - **Unit** — in-memory fakes (incl. the fake PDP), fast, the majority of tests.
  - **Integration** — Testcontainers against the real tool, per adapter/port: validates RLS isolation, the OpenFGA model + tuples, the outbox/broker, MQTT ingestion.
  - **Journey / eval** — the validation matrix (`FR-14`) on a fuller Compose stack.
- **CI runs Testcontainers** (GitHub Actions provides Docker). Container reuse and selective runs keep the integration suite's runtime sane at ~10 h/week.

## Caveats (honest)

- **LocalStack parity gaps.** SNS/SQS/EventBridge and Secrets Manager are in LocalStack community; **Cognito and IoT Core are Pro-only**. So local auth uses a lightweight **OIDC mock** (or LocalStack Pro) and local MQTT uses **Mosquitto directly** rather than IoT Core. The OIDC and broker **ports** (ADR-0003/0005) make these substitutions invisible to application code.
- Testcontainers adds per-suite startup cost; mitigated by reuse and running integration selectively, not on every unit change.

## Consequences

**Positive**
- Real-contract validation (RLS, ReBAC, messaging), not just mocks — the strongest form of `NFR-12/13`.
- Dev/prod parity: the same images locally, in CI, and in production.
- Deterministic, isolated, parallelizable tests; one approach for Python and Go.
- Fits ports-and-adapters cleanly: fake for unit, real container for integration.

**Negative / cost**
- Docker is required locally and in CI; integration suites are slower than unit.
- LocalStack's Cognito/IoT gaps must be managed through the ports.

## How it stays swappable

Compose and Testcontainers are **tooling, not architecture**. Because every tool sits behind a port, swapping a local substitute for the real thing (Mosquitto ↔ IoT Core, OIDC mock ↔ Cognito, LocalStack ↔ real AWS) is a configuration change, not a code change.
