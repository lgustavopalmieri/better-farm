# ADR-0001 — Vertical-slice modular monolith, microservices-ready

- **Status:** Accepted
- **Date:** 2025-12
- **Relates to:** `NFR-14/15/16`; product roadmap `05` §3 (vertical slices)

## Context

The MVP is built by one person at ~10 h/week over ten months. The product must be modular, feature-oriented, DDD-driven from the start, and able to become microservices later without a rewrite. Microservices now would add a distributed-systems tax (network boundaries, serialization, cross-service tracing, multiple deploy targets) at the exact moment the builder can least afford it, and for a single builder they tend to collapse into a distributed monolith — the worst outcome.

## Decision

Build a **modular monolith organized by bounded context**, each context a **vertical slice / feature folder** with its own `application / domain / infrastructure` layers. Two rules make it both modular and extractable:

1. **No cross-context table reads.** A context integrates with another only through that context's application-service interface (in-process) or through a **domain event**. Each context owns its own database schema.
2. **Ports and adapters everywhere a boundary exists.** Interfaces live in `domain`; implementations live in `infrastructure`. External dependencies (LLM, sources, broker, IdP, authorization) are always behind a port.

A context is "done as a slice" when it carries one journey step end to end (entry point → agent/tool → domain → data) and turns its validation-matrix cases green.

## Consequences

**Positive**
- Extraction to a microservice is mechanical: own schema + API contract + event port already exist (see README §8).
- Every external dependency is mockable, which the adapter/marked-synthetic requirement (`NFR-12/13`) needs anyway.
- One deployable for the Python side keeps local dev, tracing, and CI simple.

**Negative / cost**
- Discipline is on the builder: nothing at the language level stops a cross-schema read. Mitigate with schema-per-context ownership and a lint/review habit.
- Vertical slices can duplicate small bits of plumbing across contexts; accepted in exchange for independence.

## How it stays swappable

The extraction recipe in README §8 is the exit path. Nothing here assumes a single process forever; it assumes a single process *until a context earns its own*.
