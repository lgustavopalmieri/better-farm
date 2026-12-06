# MVP — Architecture and non-functional requirements

> These requirements carry the MVP's **Objective B** (robust software architecture and engineering) and the foundation's enterprise/scale concerns (`00-discovery` §7; `01-foundation/04` invariants; `01-foundation/05` Principle 10).
>
> **Posture:** the PM writes _what must hold and how it will be checked_; **engineering confirms feasibility, chooses the stack, and estimates effort** (`01-mvp-definition-and-scope.md` §8, M4; guardrail: the PM does not rule on technical feasibility). Each requirement is `NFR-n` with an acceptance check. Priority is MoSCoW for the MVP.

## 1. Fitness-function framing

Objective A (product) is validated by the journey and the agent matrix. Objective B is validated by these **architecture fitness functions** — checks that the system has the properties that let it scale, internationalize, and grow a marketplace later without a rewrite. A capability is only "done" when it passes its functional acceptance (PRD) _and_ the fitness functions it touches here.

```mermaid
flowchart LR
    subgraph App [Application]
      AG[Agent orchestrator] --> SVC[Domain services\nfeasibility · plan · records]
    end
    SVC --> DB[(Tenant-isolated store\n+ audit)]
    ING[Sensor ingestion\ndecoupled · async · idempotent] --> BUS[(Event/queue)]
    BUS --> SVC
    SVC --> ADP[Adapters\nclimate · knowledge · sources]
    ADP --> EXT[(Official / scientific sources\nreal ⇄ marked-synthetic)]
    App --> OBS[(Observability\ntraces · errors · AI cost · versions)]
    SVC -. seam .-> MKT[[marketplace events\nseam only, not built]]
    PKG[[coverage-package abstraction\none active: Brazil]] --> SVC
```

## 2. Multi-tenancy, roles, and audit

**NFR-1 — Tenant isolation (M).**

- Given two tenants, When either reads or writes data, Then neither can access the other's data by any path; isolation is enforced at the data layer, not only in the UI.
- Fitness check: an automated test attempts cross-tenant access and is denied.

**NFR-2 — Simple roles, least privilege (M).**

- Given roles owner / family member / technical collaborator, When a member acts, Then only that role's permitted actions succeed.
- Fitness check: a permission matrix test passes for each role × action.

**NFR-3 — Audit of recommendations (M).**

- Given any feasibility verdict, plan, alert, or triage output, Then the audit log records who/when, the sources (provenance/version/date), and the rule/prompt/tool versions applied (ties to PRD FR-13).
- Fitness check: for a sampled recommendation, the full provenance chain is reconstructable from the audit log.

## 3. Asynchrony, decoupling, idempotency

**NFR-4 — Decoupled sensor ingestion (S).**

- Given simulated MQTT telemetry, When readings arrive, Then ingestion runs in a path decoupled from the request/response app, so a telemetry burst or outage does not degrade the interactive journey.
- Fitness check: the app serves the journey while ingestion is paused or flooded.

**NFR-5 — Asynchronous integrations and routines (S).**

- Given climate queries and monitoring routines, When they run, Then they execute asynchronously and failures retry without blocking the user.

**NFR-6 — Idempotent events and commands (M for ingestion paths).**

- Given a duplicated event or command (same idempotency key), When processed again, Then the effect occurs once.
- Fitness check: replaying an event produces no duplicate reading, alert, or record.

> **Teaching note.** Idempotency here is the same discipline you already use for at-least-once message delivery: dedupe on a key so a retried sensor reading or a replayed command never double-counts. Simulated sensors are enough to prove the property; real devices drop into the same contract later.

## 4. Observability and AI-cost control

**NFR-7 — Tracing of agent turns and tool calls (M).**

- Given any journey interaction, Then a trace captures the agent turns, the tool calls with arguments, the knowledge retrieved, and the versions in effect.
- Fitness check: a completed journey is fully reconstructable from traces.

**NFR-8 — Error tracking (M).**

- Given an error anywhere in the journey or ingestion, Then it is captured with context and surfaced to monitoring.

**NFR-9 — AI-cost accounting and budget (M).**

- Given LLM and tool usage, Then tokens and cost are accounted per interaction and per completed journey, with a budget and an alert on breach.
- Fitness check: a cost report per completed journey exists; exceeding the budget raises an alert.

> **Teaching note.** AI cost is a first-class non-functional property here, like latency or memory. Accounting it per completed journey (not per call) ties spend to delivered value and is exactly the kind of operational maturity the MBA showcase is meant to demonstrate.

## 5. Versioning of prompts, tools, knowledge, evaluations

**NFR-10 — Everything versioned, version recorded on output (M).**

- Given prompts, tools, the RAG/knowledge corpus, and the evaluation suite, Then each is versioned, and every recommendation records the versions that produced it (ties to PRD FR-13, agent spec §8).
- Fitness check: given a past recommendation, the exact prompt/tool/knowledge/rule versions are retrievable.

**NFR-11 — Evaluation gates releases (M).**

- Given a change to any versioned artifact, When the validation matrix runs in CI, Then a regression against recorded baselines blocks release (ties to PRD FR-14, agent spec §8).

## 6. Adapters and mock strategy

**NFR-12 — Interchangeable adapters for external sources (M).**

- Given climate, knowledge, and other external sources, Then each is behind an adapter interchangeable between real integration and marked-synthetic fixtures without changing callers.
- Fitness check: switching an adapter from real to synthetic requires no change in domain services.

**NFR-13 — Mocks modeled from real contracts, always marked (M).**

- Given development fixtures, Then they are modeled on real source contracts, carry identified provenance, and are marked synthetic; no fixture is ever presented as a current real condition or official recommendation (Principle 11; PRD VM-09).

## 7. Readiness seams (built to the seam, not as features)

**NFR-14 — Coverage-package abstraction, international-ready (M).**

- Given the single active Brazil package, Then coverage (divisions, language/units/timezone/calendar, source registry, adapters, crops/cultivars/rules, regulations, tests, review points) is modeled as a **package abstraction** with exactly one active instance; no Brazil-specific rule, unit, or language is hardcoded into generic code.
- Fitness check: a second (empty/stub) package can be registered and the system still routes only to the active one and abstains for the other; no generic test assumes Brazil.

**NFR-15 — Marketplace data/event seam (S).**

- Given harvest/cost/surplus records, Then they are emitted/stored in a shape a future separate `better-farm-marketplace` app could consume, through a defined seam; no marketplace feature, schema ownership, selling UI, or price logic is built (`01` §5).
- Fitness check: a surplus record produces a well-formed domain event at the seam; nothing consumes it in the MVP.

**NFR-16 — Environment/system as first-class entities (M).**

- Given the single chosen environment/system, Then Environment and Growing System are model entities that parameterize feasibility, plan, and monitoring, so adding another environment later is data/config, not a redesign.

> **Teaching note.** A "seam" is a tested boundary where future work attaches. NFR-14 and NFR-15 are the engineering expression of the foundation's "global architecture from the start": the hard part (the abstraction and the event contract) is proven now with one package and zero marketplace consumers, so the large later work plugs in instead of forcing a rewrite. This is coding to an interface, applied at the product-architecture scale — and it is precisely what demonstrates the MBA's "robust architecture" objective without expanding MVP scope.

## 8. Security, privacy, data protection

**NFR-17 — LGPD-aware personal data handling (M).**

- Given users' personal data, Then collection, storage, access, and deletion follow LGPD-aligned practices (lawful basis, minimization, subject rights), with the legal-regulatory domain confirming specifics (PRD §11).
- Fitness check: a data-subject export/delete path exists for a tenant's personal data.

**NFR-18 — Secrets and least privilege (M).**

- Given credentials for external sources, Then secrets live in env/vault, never in code or logs; services run with least privilege.

## 9. Performance and accessibility

**NFR-19 — Interactive latency budget (S).**

- Given a feasibility or plan request on the web channel (M2/D10), Then the grounded interactive response meets a target of **p95 ≤ ~5 s** with a first streamed token in **≤ ~2 s**; long work (climate fetch, ingestion, plan generation) runs async and streams or notifies.
- These numbers are a **PM-proposed starting target**; the software/solutions architect confirms or adjusts them against the chosen model (e.g., Bedrock) and the web channel (§11).

**NFR-20 — Accessible, low-barrier UI (M).**

- Given the audience (no assumed technical training, no costly equipment), Then the UI uses plain language, supports low-literacy and low-bandwidth use, and keeps a manual-record path that completes the journey without any sensor (Principle 8).

**NFR-21 — Honest degradation, not full offline (S).**

- Given limited connectivity (M3 decided, D11: online-first), Then the product degrades gracefully (manual records, cached content) and states what needs connectivity; full offline operation is out of MVP scope.

## 10. Scale honesty

**NFR-22 — No unproven scale claims (M).**

- Given "supports many users" as an architectural goal, Then the MVP claims only the scale it has actually load-tested; capacity is a planning exercise, not a marketing claim (`01-foundation/04`).

## 11. Requirements that explicitly need engineering confirmation

The following are intentionally left for engineering to decide and estimate; the PM states the need and the acceptance check, not the solution:

- Stack, runtime, datastore, message bus, and retrieval/vector technology (M4).
- Channel implementation and its latency/UX implications (M2) → sets NFR-19's concrete budget.
- Connectivity strategy specifics (M3) → refines NFR-21.
- Whether `triage_image` uses a dedicated CV/ML model or a multimodal LLM (agent spec §4).
- Concrete tooling for tracing, cost accounting, and CI eval gates (NFR-7, NFR-9, NFR-11).

### Candidate technology palette (operator-provided; architect maps placement — D13)

The operator named a candidate stack. **The software/solutions architect decides what goes where, and may substitute**; the PM records it as input and does not bind any requirement to a specific technology. The "suggested mapping" column holds the operator's hypotheses, not decisions.

| Concern                      | Candidate options (operator)                    | Operator's suggested mapping (hypothesis) |
| ---------------------------- | ----------------------------------------------- | ----------------------------------------- |
| AI / ML / RAG                | Python or TypeScript                            | —                                         |
| Frontend                     | TypeScript + React or Angular                   | web, chat-centric (D10)                   |
| Backend services             | Node.js, Go, Java (Spring Boot), NestJS/Express | Go where it fits                          |
| Vector store                 | pgvector or other robust engines                | —                                         |
| Datastores                   | PostgreSQL; MongoDB where it fits; Redis        | —                                         |
| Eventing / async             | Kafka                                           | asynchronous plan generation              |
| Fine-grained authorization   | OpenFGA                                         | per-tenant/role checks (NFR-1, NFR-2)     |
| Authentication               | Keycloak                                        | —                                         |
| Realtime (dashboards / KPIs) | WebSocket or SSE                                | live monitoring (NFR-7)                   |
| Telemetry / IoT              | MQTT + IoT                                      | simulated sensors (FR-8, NFR-4)           |
| Infra / cloud                | Kubernetes, AWS, Bedrock, Terraform             | —                                         |
| CI/CD                        | GitHub + GitHub Actions                         | eval gate (NFR-11)                        |

The architect confirms placement against the NFRs above and sets the concrete NFR-19 latency and NFR-9 cost budgets.

## 12. Sources

- Internal: `00-discovery/00` §7 (enterprise/scale concerns); `01-foundation/04` (cross-horizon invariants, scale honesty); `01-foundation/05` (Principle 10, LGPD); `02-mvp-prd.md` (FR links); `03-ai-agent-spec-and-validation-matrix.md` (versioning/eval loop).
- No new external facts; LGPD specifics are a legal-regulatory domain dependency (PRD §11).
