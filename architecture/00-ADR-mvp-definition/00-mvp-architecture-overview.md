# better-farm — MVP Architecture

> The architecture decisions for the MVP, and the reasoning behind them.
>
> **How to read this.** This document is the map: the forces, the big picture, the bounded contexts, the folder layout, and the cross-cutting concerns. Each hard decision has a short **ADR** alongside this file in the `00-ADR-mvp-definition/` set, recording its context, the decision, and its consequences. Start here, follow a link when you want the "why".
>
> **Source of truth.** Product scope and requirements live in [`product/02-mvp/`](../../product/02-mvp). This document maps those requirements (`FR-n`, `NFR-n`, `VM-n`) onto a technical shape. Where a requirement is named, it is the authority; this document only decides placement.

---

## 1. The forces that shape every decision

Three constraints pull on every choice below. When options tie on merit, these break the tie.

| Force                                                                                      | Consequence                                                                                                                                                      |
| ------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **One builder, ~10 h/week, Dec 2026 → Sep 2027**                                           | Favor managed services and one tested seam over operational weight. Protect the spine (an honest decision) above all showcases.                                  |
| **Dual objective** (a real product journey **and** an engineering/AI showcase for the MBA) | Build the _properties_ the NFRs ask for (isolation, async, idempotency, versioning, seams), not a maximal product list. Prove each property once, behind a port. |
| **The one rule** (below)                                                                   | The domain is deterministic and testable; the LLM only orchestrates and explains.                                                                                |

### The one rule

> The language model is the **interface, orchestrator, and explainer** — never the source of agronomic truth (`product/01-foundation/01`).

Architecturally this means: **domain services are pure and deterministic; the agent is an application-layer orchestrator that may only read state and call those services as tools.** Agronomic facts come from versioned rules, calculations, and curated knowledge — never from generated prose. Every mechanism below exists to keep this true.

---

## 2. Big picture

```mermaid
flowchart TB
    UI[Responsive web · React/TS\nchat-centric · SSE stream]
    EDGE[Edge · CloudFront + WAF + ALB\nTLS · per-IP rate limiting]

    subgraph CORE["core — Python modular monolith (FastAPI)"]
      AG[Conversation / Agent orchestration\nLangGraph · tools = domain services]
      COV[Coverage]
      ADV[Advisory / Feasibility]
      PLN[Planning]
      KN[Knowledge / RAG]
      PH[Plant health / Triage]
      FARM[Farm / Production]
      CYC[Cycle / Records]
      IDN[Identity & Access]
      AUD[Audit / Provenance]
      EVL[Evaluation harness]
    end

    subgraph GO["Go services (throughput)"]
      MON[Monitoring / Telemetry\ningestion · thresholds · alerts]
      KPI[Real-time KPIs\nprojections / read models]
      MKT[[Marketplace — post-MVP\nevent consumer only]]
    end

    BUS[(Event bus · outbox → SNS/SQS/EventBridge\nbroker behind a port)]
    DB[(PostgreSQL\nschema-per-context · pgvector · outbox · RLS)]
    FGA[OpenFGA · PDP\nauthorization decisions]
    IDP[Cognito\nauthentication · OIDC]
    OBS[(Observability\nOTel traces · LangSmith · AI cost)]
    EXT[(External sources via adapters\nZARC/climate · knowledge · real ⇄ marked-synthetic)]
    MQTT[(MQTT broker\nsimulated sensors)]

    UI <--> EDGE
    EDGE <--> AG
    EDGE <--> KPI
    AG --> COV & ADV & PLN & KN & PH & FARM & CYC
    CORE --> DB
    CORE -. authn .-> IDP
    CORE -.->|authorize every command/query · PEP→PDP| FGA
    GO -.->|authorize every command/query · PEP→PDP| FGA
    ADV & PLN --> EXT
    KN --> EXT
    MQTT --> MON
    MON --> GO
    CORE --> BUS
    GO --> BUS
    BUS --> CORE
    BUS --> GO
    CYC -. seam .-> MKT
    CORE --> OBS
    GO --> OBS
```

---

## 3. Architecture style — modular monolith + a few Go services

The style is a **vertical-slice, feature-oriented modular monolith in Python**, plus **a small number of Go services** for the throughput contexts. It is **microservices-ready**, not microservices now. See **[ADR-0001](./0001-modular-monolith-vertical-slice.md)** and **[ADR-0002](./0002-polyglot-python-go.md)**.

Two rules keep "modular" honest and "ready" true:

1. **A context never reads another context's tables.** It talks through the other context's application service (in-process call, same language) or through a **domain event** on the bus. Each context owns its own schema.
2. **A language boundary falls exactly on a context boundary.** Contexts integrate only by **contract** (events + API schemas), never by a shared code library. This is what makes the Python↔Go split cheap and the later extraction mechanical.

### Vertical slice inside a context

Each context is a feature folder with its own layers; each use case is a slice that carries the flow from entry point to data:

```
contexts/<context>/
  application/     # use cases — one command/query handler per slice
  domain/          # aggregates, value objects, domain events, PORTS (interfaces)
  infrastructure/  # adapters, repositories, HTTP routes, tool/LLM/source adapters
```

Ports (interfaces) live in `domain`; their adapters live in `infrastructure`. This is how every external dependency — LLM, climate source, broker, IdP, authorization engine — stays swappable and mockable (`NFR-12`, `NFR-13`).

### Where CRUDs live

There is no generic CRUD layer. A create/read/update/delete operation belongs to the **context that owns the aggregate**, as a use case in that context's `application` layer, with a repository port in `domain` and its adapter in `infrastructure`. Consequences:

- Most CRUDs are in the **Python core** (Farm/Production, Identity's tenant/role graph, Cycle/Records, the Coverage registry, Knowledge-corpus admin). The **Go contexts own their own CRUDs** (readings, threshold config, alerts, KPI read models) — never written from Python, which would cross a context boundary.
- **Aggregates with invariants go through use cases**, not raw CRUD, and may emit domain events. Genuinely simple reference/config data (registries) can be thin CRUD. Rich where there is behavior, thin where it is just data — avoid the anemic-CRUD trap.
- Every CRUD rides the cross-cutting rails: the tenant context (RLS) and a PDP (OpenFGA) check on every write (§6). "Simple CRUD" still gets isolation and authorization.
- A small internal repository base may cut boilerplate _within_ a service, but there is no CRUD library shared across contexts — that would couple them.

---

## 4. Bounded contexts

| Context                                | Language | DDD role             | Owns                                                                                                                            |
| -------------------------------------- | -------- | -------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| **Conversation / Agent Orchestration** | Python   | Interface (upstream) | Chat sessions, LangGraph flow, tool routing, abstention, streaming. Calls other contexts _as tools_ (anti-corruption boundary). |
| **Coverage**                           | Python   | Core / strategic     | `check_coverage`, coverage-package abstraction (`NFR-14`), source registry, the abstention decision.                            |
| **Advisory / Feasibility**             | Python   | Core                 | `assess_feasibility` — versioned, deterministic rules; guided data collection; climate-risk adapter calls.                      |
| **Planning**                           | Python   | Core                 | `compute_plan` — deterministic steps, calendar, cost.                                                                           |
| **Knowledge / RAG**                    | Python   | Supporting           | `search_knowledge`, curated corpus, provenance + version, pgvector retrieval.                                                   |
| **Plant Health / Triage**              | Python   | Core                 | `triage_image` (multimodal), bounded hypotheses, human referral.                                                                |
| **Farm / Production**                  | Python   | Core                 | Production unit, growing area; **Environment** and **Growing System** as first-class entities (`NFR-16`).                       |
| **Cycle / Records**                    | Python   | Core                 | Harvest/cost/surplus, cross-cycle memory, the **marketplace event seam** (`NFR-15`).                                            |
| **Identity & Access**                  | Python   | Generic              | Canonical user/tenant/membership graph; the three roles; the IdP is an adapter.                                                 |
| **Audit / Provenance**                 | Python   | Supporting           | Who/when, sources, rule/prompt/tool versions behind every recommendation (`NFR-3`, `FR-13`).                                    |
| **Evaluation**                         | Python   | Supporting           | Validation-matrix harness, datasets, the CI release gate (`FR-14`, `NFR-11`).                                                   |
| **Monitoring / Telemetry**             | **Go**   | Supporting           | MQTT ingestion (decoupled, async, idempotent — `NFR-4/6`), deterministic threshold evaluation, alert raising (`FR-8/9`).        |
| **Real-time KPIs**                     | **Go**   | Supporting           | Event-driven projections / read models, pushed to dashboards (CQRS read side).                                                  |
| **Marketplace**                        | **Go**   | — (post-MVP)         | Not built in the MVP. Consumes `SurplusRecorded`/`HarvestRecorded` later. The MVP only emits the events.                        |

The language split is not arbitrary: **Python holds the AI-heavy contexts** (the agent frameworks are Python — see [ADR-0007](./0007-ai-stack-langgraph-langsmith-ragas.md)); **Go holds the throughput contexts** that need concurrency and no LLM. The framework boundary and the language boundary land in the same place.

---

## 5. Repository layout — a Turborepo monorepo

One monorepo, orchestrated by **Turborepo** (see [ADR-0010](./0010-monorepo-turborepo.md)). `apps/*` are independently deployable units; `packages/*` are shared, language-neutral or TS-only.

```
better-farm/                    # monorepo root — turbo.json, pnpm-workspace.yaml
  apps/
    web/                        # React/TS frontend (chat-centric, SSE)
    core/                       # Python FastAPI modular monolith
      src/
        contexts/               # one folder per bounded context (see §4)
          conversation/ coverage/ advisory/ planning/ knowledge/
          plant_health/ farm/ cycle/ identity/ audit/ evaluation/
        shared_kernel/          # TenantId, Money, units, Provenance, Version, Result
        platform/               # db, outbox, event-bus / auth(OIDC) / PDP(authz) / RateLimiter ports + adapters
      tests/
    monitoring/                 # Go service — ingestion · thresholds · alerts · KPIs
      internal/
        ingestion/ thresholds/ alerts/ kpi/
        platform/               # db, outbox, event-bus / auth / PDP(authz) / RateLimiter ports + adapters
      cmd/
    marketplace/                # Go — post-MVP stub, event consumer
  packages/
    contracts/                  # language-neutral source of truth; codegen for TS/Python/Go:
      events/                   #   event schemas (CloudEvents envelope + JSON Schema / protobuf)
      openfga/                  #   authorization model — the canonical ReBAC DSL
      api/                      #   service API specs (OpenAPI)
    tsconfig/  eslint-config/   # shared TS tooling
  infra/                        # Terraform (ECS Fargate, RDS, SNS/SQS, Cognito, OpenFGA, IoT/MQTT, CloudFront/WAF/ALB)
```

> Turborepo runs the task graph (`build` / `test` / `lint` / `dev`) across apps and caches results. It is JS-first: the Python and Go apps are wrapped as Turbo tasks that call their native toolchains (uv/poetry, `go`), which still do the real build. Editing `packages/contracts` reruns dependents' codegen and tests through the task graph. Each app stays independently deployable (ADR-0008) — the monorepo organizes _source_, not deployment. See [ADR-0010](./0010-monorepo-turborepo.md).

---

## 6. Cross-cutting concerns

| Concern                     | Decision                                                                                                                                                                                                                                                                                                                                                                                                                     | ADR / NFR                                                                        |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| **Multi-tenancy**           | Canonical tenant graph in Identity; **Postgres Row-Level Security** enforces isolation at the data layer; an automated cross-tenant test is a fitness function.                                                                                                                                                                                                                                                              | `NFR-1` · [ADR-0006](./0006-postgresql-single-datastore.md)                      |
| **Authentication**          | **Cognito** now, behind an **OIDC port**. Keycloak is a drop-in later (both speak OIDC). Our DB keeps the canonical user/tenant graph so the IdP is replaceable.                                                                                                                                                                                                                                                             | [ADR-0003](./0003-authentication-cognito-oidc-port.md)                           |
| **Authorization**           | **OpenFGA from day one**, behind a `PolicyDecisionPoint` **port in each language**. The ReBAC model is canonical in `contracts/openfga`; each service models its own typed check vocabulary and applies it through the port. Checks are object/relationship-grained from the start, and enforced at each context's use case (PEP) — never in the agent — see "Authorization is enforced on every protected operation" below. | [ADR-0004](./0004-authorization-openfga-ports.md) · `NFR-2`                      |
| **Edge & rate limiting**    | **CloudFront + WAF + ALB** at the edge (no API Gateway in the MVP — it fits SSE/streaming poorly). Rate limiting is layered: WAF per-IP (anonymous/DDoS), application per-tenant/user behind a `RateLimiter` port, and an agent **budget guard** per tenant (tokens/cost). API Gateway is deferred until a public third-party API needs it.                                                                                  | [ADR-0009](./0009-edge-and-rate-limiting.md) · `NFR-9`                           |
| **Async & decoupling**      | **Transactional outbox** in each service's DB; a relay publishes to a broker (**SNS/SQS/EventBridge**) behind a port. Heavy work (plan generation, climate fetch, triage, ingestion) runs as async jobs with an **idempotency key**. The outbox makes the _trigger_ reliable; the LLM call runs in the worker, never inside a DB transaction.                                                                                | [ADR-0005](./0005-async-transactional-outbox.md) · `NFR-4/5/6`                   |
| **Observability & AI cost** | **OpenTelemetry** traces across Python and Go (context propagated through event metadata); **LangSmith** for agent turns, tool calls, token cost per journey, prompt versions. Cost accounted per completed journey, with a budget alert.                                                                                                                                                                                    | [ADR-0007](./0007-ai-stack-langgraph-langsmith-ragas.md) · `NFR-7/8/9`           |
| **Versioning & eval gate**  | Prompts, tools, rules, and the knowledge corpus are versioned; the version is recorded on every output. A **pytest/promptfoo harness** runs the validation matrix in CI and **fails the build on regression**.                                                                                                                                                                                                               | [ADR-0007](./0007-ai-stack-langgraph-langsmith-ragas.md) · `NFR-10/11` · `FR-14` |
| **Adapters & mocks**        | Every external source (climate/ZARC, knowledge) sits behind an adapter interchangeable between real and **marked-synthetic** fixtures, with no change to callers.                                                                                                                                                                                                                                                            | `NFR-12/13`                                                                      |
| **Dev/test environment** | **Docker Compose** for the full local stack (Postgres, OpenFGA, Mosquitto, LocalStack); **Testcontainers** for every tool-integration test (ephemeral, isolated, in Python and Go). Unit tests keep in-memory fakes; integration validates the real tool (RLS, ReBAC model, messaging). | [ADR-0011](./0011-local-dev-test-environment.md) · `NFR-11/12/13` |
| **Readiness seams**         | Coverage-package abstraction (one active: Brazil); marketplace event seam emitted but unconsumed. Both built to the seam and tested, not implemented as features.                                                                                                                                                                                                                                                            | `NFR-14/15/16`                                                                   |

### Authorization is enforced on every protected operation

Authorization gates **every** protected action — writes (create a plan, grant a role) and reads (view a plans table, a results list, a dashboard) alike. Two roles make this precise:

- **PDP (Policy Decision Point) = OpenFGA** — _decides_ "may this subject do this action on this resource?"
- **PEP (Policy Enforcement Point) = the application-service boundary of each context** (the command/query handler) — _asks the PDP and enforces the answer_ before executing.

The check lives at the **use case of each context**, not in the conversation layer, because the agent is **not a trust boundary**: the same operation can be reached by a direct API call, a future channel (e.g. WhatsApp), or another service, and all must be gated. The LLM **never decides authorization** — that would put a non-deterministic, prompt-injectable component in charge of access and break the product's own "LLM is not the source of truth" rule. The agent's only job here is to **propagate the authenticated subject + tenant** into every tool call; the tool (a context use case) runs the PEP → PDP check.

A coarse entitlement check _may_ also run early (at the edge or at the start of the agent turn) to fail fast and avoid spending tokens on something the user cannot do — an optimization, not the authoritative gate. The authoritative, object-grained check happens at the use case, where the concrete resource id is known.

```mermaid
sequenceDiagram
    participant U as User (authenticated)
    participant E as Edge (authn · Cognito/OIDC)
    participant AG as Agent (Conversation)
    participant UC as Context use case (PEP)
    participant FGA as OpenFGA (PDP)
    U->>E: request (make plan / grant role / view dashboard)
    E->>AG: identity verified (subject + tenant)
    Note over AG: routes and PROPAGATES subject+tenant;<br/>never decides authorization
    AG->>UC: call tool = use case (subject, tenant, resource)
    UC->>FGA: authorize(subject, action, resource)?
    alt denied
        FGA-->>UC: no
        UC-->>AG: AuthorizationError — nothing executed
    else allowed
        FGA-->>UC: yes
        UC->>UC: execute, emit events, write audit
    end
```

This is why `check_coverage`, `assess_feasibility`, `compute_plan`, and the Go dashboard/query handlers each sit behind a PEP: the gate holds no matter the entry path, in both Python and Go, against the single OpenFGA PDP (ADR-0004).

---

## 7. Data and messaging

- **One PostgreSQL** (Amazon RDS) is the primary store: relational data, `JSONB` for document-shaped data (structured plans, cycle memory), **pgvector** for RAG, the **outbox** table, and **RLS** for tenant isolation. Each context owns its own **schema**; no cross-schema reads. The Go monitoring service owns its own readings store (its own schema or DB). No MongoDB. Redis only if a concrete need appears. See [ADR-0006](./0006-postgresql-single-datastore.md).
- **Event bus** is the integration backbone between services and the seam for the future marketplace. Intra-monolith events may stay in-process; cross-service and durable integration events go through the broker via each service's outbox relay. The broker (SNS/SQS or EventBridge) sits behind a port, so Kafka is a later swap if throughput ever demands it. See [ADR-0005](./0005-async-transactional-outbox.md).
- **MQTT** (Mosquitto or AWS IoT Core) carries simulated sensor telemetry into the Go monitoring service, on a path decoupled from the interactive app (`NFR-4`).

---

## 8. How a context becomes a microservice

Because the rules in §3 hold, extraction is mechanical, not a rewrite:

1. The Python module already owns its schema and exposes an application-service interface → deploy it as its own FastAPI process.
2. Replace in-process calls to it with calls over its existing API contract (already defined in `contracts/api`).
3. Flip its event publishing/consuming from the in-process bus to the broker — the port and the event schema already exist.
4. Move its schema to its own database.

The Go contexts are already separate deployables, so they are "extracted" from birth. The marketplace is the proof: it plugs into the existing event seam with zero change to the MVP.

---

## 9. Roadmap mapping

The product roadmap (`product/02-mvp/05` §3) is vertical slices S0–S5. The operator chose **everything in from the start** at ~10 h/week, so the heavy foundations are front-loaded into **Slice 0**:

- **Slice 0 — Foundations:** both runtimes (Python monolith + Go monitoring) and their contracts repo; tenancy + RLS; Cognito (OIDC port) + OpenFGA (PDP ports); outbox + broker + idempotency; OTel + LangSmith; the eval-harness skeleton and CI gate; adapter + marked-synthetic scaffolding.
- **Slices 1–5:** as in the product roadmap — honest decide → plan → grow/monitor → triage/close → resilience & hardening.

> **Honest consequence (not a re-litigation of the decision).** Front-loading every foundation makes Slice 0 the heaviest slice for a solo builder at 10 h/week. The spine — an honest feasibility decision with abstention and the eval gate — stays the priority: if time compresses, the _showcase breadth_ (a second Go context, deeper dashboards) flexes before the honesty spine does. This is recorded so the trade-off is visible, not to reopen it.

---

## 10. Decisions (ADR index)

ADRs use a short format: **Context → Decision → Consequences**, plus how the decision stays swappable. Status is `Accepted` unless noted.

| ADR                                                  | Decision                                                                |
| ---------------------------------------------------- | ----------------------------------------------------------------------- |
| [0001](./0001-modular-monolith-vertical-slice.md)    | Vertical-slice modular monolith, microservices-ready                    |
| [0002](./0002-polyglot-python-go.md)                 | Polyglot: Python for AI contexts, Go for throughput contexts            |
| [0003](./0003-authentication-cognito-oidc-port.md)   | Authentication via Cognito behind an OIDC port (Keycloak-ready)         |
| [0004](./0004-authorization-openfga-ports.md)        | Authorization via OpenFGA from day one, behind per-language PDP ports   |
| [0005](./0005-async-transactional-outbox.md)         | Async via transactional outbox + broker; the "outbox with LLMs" pattern |
| [0006](./0006-postgresql-single-datastore.md)        | Single PostgreSQL (pgvector + outbox + RLS + schema-per-context)        |
| [0007](./0007-ai-stack-langgraph-langsmith-ragas.md) | AI stack: LangGraph + LangSmith + Ragas, LLM behind a port to Bedrock   |
| [0008](./0008-deployment-ecs-fargate.md)             | Deploy on ECS Fargate with Terraform; no Kubernetes for the MVP         |
| [0009](./0009-edge-and-rate-limiting.md)             | Edge (CloudFront + WAF + ALB) and layered rate limiting                 |
| [0010](./0010-monorepo-turborepo.md)                 | Turborepo polyglot monorepo                                             |
| [0011](./0011-local-dev-test-environment.md)             | Local dev/test environment: Docker Compose + Testcontainers             |

---

## 11. Open points

- **Weekly capacity is fixed at ~10 h/week** (resolves the open part of `05` M4). The NFR-19 latency budget and the NFR-9 cost budget are still to be set with the chosen Bedrock model during Slice 0.
- **`triage_image`**: multimodal LLM vs. a dedicated CV model is deferred to the Plant Health slice (`03` §9); it sits behind a tool port either way.
- **ZARC programmatic access** (portal/dataset vs. API) must be confirmed when the climate adapter is built (`05` §M1).
