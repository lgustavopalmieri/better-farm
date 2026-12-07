# ADR-0004 — Authorization via OpenFGA from day one, behind per-language PDP ports

- **Status:** Accepted
- **Date:** 2025-12
- **Relates to:** ADR-0002 (polyglot), ADR-0003 (auth is separate); `NFR-2` (least-privilege roles), `NFR-3` (audit); `product/01-foundation/03` (physical operation needs authorization/supervision/audit)

## Context

The MVP has three roles today (owner, family member, technical collaborator) and a multi-tenant model. A future direction (robotics / humanoids, delegated technical collaborators acting within a tenant) needs **relationship- and context-grained** authorization — "may actor A perform action X on object Y, under condition Z" — which role-based `if` checks model badly.

The expensive part of authorization is not the engine; it is (a) **modeling** the relationships and (b) the **granularity** of the checks. Granularity is sticky: coarse role checks scattered through the code are costly to re-granularize later. In a polyglot system, in-code authorization would also be **duplicated in both Python and Go**. A centralized authorization service avoids that duplication and makes the model auditable — which fits a product whose whole value is trust and provenance.

## Decision

- Adopt **OpenFGA from the start** as the authorization service (Zanzibar / ReBAC model). It runs as a container backed by its own PostgreSQL store.
- The **authorization model (ReBAC schema) is canonical** in `contracts/openfga` (the DSL), shared by both languages.
- **Each service accesses authorization through its own `PolicyDecisionPoint` (PDP) port**, and **each language models its own typed check vocabulary and hierarchy mapping** against that port — e.g. `can_edit_production_unit(subject, unit)` — rather than calling OpenFGA directly from the domain. The OpenFGA adapter implements the port. This keeps authorization consistent with the ports-and-adapters architecture used everywhere else and keeps the engine an implementation detail.
- **Checks are object/relationship-grained from day one**, even where today's rule is role-coarse. The grain is the sticky decision; the engine is swappable.
- Relationship **tuples** `(user, relation, object)` are the authorization data. They are written through the PDP port; the OpenFGA store holds them.

## Enforcement point (PEP vs PDP)

Authorization has two roles that must not be conflated:

- **PDP (Policy Decision Point) = OpenFGA** — _decides_ a request.
- **PEP (Policy Enforcement Point) = the application-service boundary of each context** (every command/query handler / use case) — _asks the PDP and enforces the answer before executing_.

Rules:

1. **The PEP gates every protected operation — writes and reads alike** (create a plan, grant a role, list plans, open a dashboard). A read handler checks before returning data, the same as a write handler.
2. **The agent is not a trust boundary.** Enforcement is at the use case, not in the conversation layer, because the same operation is reachable by a direct API call, a future channel, or another service. The agent only **propagates the authenticated subject + tenant** into each tool call; the tool (a use case) runs the check.
3. **The LLM never decides authorization.** A non-deterministic, prompt-injectable component must not be the access gate — this also follows directly from the product's "LLM is not the source of truth" rule.
4. **Optional fail-fast.** A coarse entitlement check may run at the edge or at the start of an agent turn to avoid spending tokens on a forbidden request; it is an optimization. The authoritative, object-grained check runs at the use case, where the concrete resource id is known.
5. **Polyglot reinforcement.** Both the Python PEPs and the Go PEPs consult the one OpenFGA PDP, so authorization is defined once and never reimplemented per language.

## Consequences

**Positive**

- One authorization model serves Python and Go — no duplicated RBAC across languages.
- Object-grained checks are in place from the start, so the future (fine-grained delegation, supervised machine actions) is a model extension, not a re-granularization.
- A centralized, tuple-based model is auditable and testable, aligned with `NFR-3` and the foundation's robotics authorization/supervision/audit requirement.

**Negative / cost**

- OpenFGA is one more service to run and a ReBAC learning curve. Accepted: the operator values demonstrating it, and in a polyglot system it is _less_ work than duplicating authz in two languages.

## How it stays swappable / testable

- Because the domain calls the PDP port, the OpenFGA adapter can be replaced (e.g., Amazon Verified Permissions / Cedar) without touching checks.
- Unit tests use an **in-memory fake PDP**, so most tests need no running OpenFGA (consistent with the adapter/mock philosophy, `NFR-12/13`). Integration tests run against a **real OpenFGA via Testcontainers** to validate the ReBAC model and tuples (ADR-0011).
- Migration readiness: the tuples are already in OpenFGA shape, so moving to another engine is a tuple export/import, not a check rewrite.
