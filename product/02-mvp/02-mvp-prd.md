# MVP — Product Requirements Document (PRD)

> Anchor document for the MVP build. Scope boundaries are fixed in `01-mvp-definition-and-scope.md`; the agentic-AI surface and validation matrix in `03-ai-agent-spec-and-validation-matrix.md`; architecture/non-functional requirements in `04-architecture-and-nfr-requirements.md`; metrics, roadmap, and open decisions in `05-roadmap-prioritization-and-decisions.md`.
>
> Convention: functional requirements are `FR-n`, each with Given/When/Then acceptance criteria — the feature's acceptance tests. Requirements that touch agent behavior reference a validation-matrix case `VM-n` defined in `03`.

## 1. Context and problem (who suffers, why now)

A person with a plot, a balcony, a greenhouse, or a few containers wants to produce food — to eat, to sell, or both — and hits questions they cannot reliably answer: what can I grow here given my climate, water, soil, space, and budget; when and how; what will it cost; is this leaf a problem; what do I do with the surplus. Good agronomic advice exists but is scattered, usually out of reach without training or money, and rarely fitted to one person's conditions. General chatbots fill the gap with confident, unsourced answers that can cost a whole season (`01-foundation/01`).

**Why now, for this build.** This is also the capstone MVP for an MBA in Software Engineering with AI. The product problem and the learning problem align: building an honest, evidence-first copilot requires exactly the agentic-AI and robust-architecture engineering the MBA sets out to demonstrate (`01-mvp-definition-and-scope.md` §1).

## 2. Objective and value outcome (one measurable sentence)

> A real Brazilian smallholder completes _decide → plan → grow/monitor → close the cycle_ for one covered crop in one covered region and environment, with every recommendation showing its sources, limits, and rule version, and with the product correctly abstaining when it has no validated basis — on a multi-tenant, observable, evaluated architecture that is ready (not built) for marketplace and international coverage.

Measured by the metrics in `05` §Success metrics: feasibility correctness on covered cases, citation presence, correct-refusal rate, and journey completion by a real user.

## 3. Users and scenarios

### 3.1 Profiles

| Profile                     | Description                                                           | Design consequence                                                     |
| --------------------------- | --------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| P1 — Nervous beginner       | No technical training, own consumption, low budget, minimal equipment | Plain language; low-cost path (manual records); more guided onboarding |
| P2 — Experienced grower     | Some experience, own consumption + local sale                         | Can skip explanations; wants the plan and the data fast                |
| P3 — Technical collaborator | Rural-extension agent / family member helping a producer              | Acts within a tenant under a limited role; auditability matters        |

### 3.2 Baseline scenarios (full matrix in `03`)

- **Sc-A — Covered, sufficient evidence.** Covered crop/region/environment, user conditions complete → feasibility verdict with reasons and sources → plan.
- **Sc-B — Covered, thin evidence.** Covered combination but a decision-critical variable is missing (e.g., light, water, unknown soil) → guided data-collection request before any plan.
- **Sc-C — Not covered.** Crop, region, or environment outside the active coverage package → **abstention** with the honest statement, no guessed answer.
- **Sc-D — Suspected pest/disease.** User submits photos + description → bounded triage with hypotheses, limits, follow-up questions, human referral; never a diagnosis or prescription.
- **Sc-E — Monitoring event.** Climate reading or sensor telemetry crosses a threshold → deterministic alert and inspection recommendation.
- **Sc-F — Close the cycle.** Harvest/losses/costs/surplus recorded → cross-cycle memory.

Conditions for scenarios come from the validation matrix (`03`), not from ad-hoc examples.

## 4. Scope

Summarized here; authoritative in `01-mvp-definition-and-scope.md` §4–§5.

- **In:** onboarding/context, feasibility, coverage gate + abstention, guided data collection, plan, monitoring (climate adapter + simulated sensors + manual fallback + deterministic alerts), bounded image triage, close-the-cycle records, instructional-only resilience content, AI evaluation harness, traceability/audit.
- **Out (deferred):** marketplace/payments, more than one coverage package, all environments at once, dynamic resilience during outages, physical operation.
- **Non-goals (durable):** generic chatbot, agronomy-by-opinion, yield guarantees, definitive photo diagnosis, automatic pesticide prescription, autonomous equipment, mocks/traditional knowledge shown as scientific fact.

## 5. Flows

### 5.1 End-to-end journey

See `01-mvp-definition-and-scope.md` §3 for the journey diagram. The agent orchestrates every step through tools; it never answers agronomic questions from its own memory (`03`).

### 5.2 Feasibility with coverage gate and abstention (the decisive flow)

```mermaid
sequenceDiagram
    participant U as User
    participant A as LLM agent (orchestrator)
    participant C as check_coverage (tool)
    participant F as assess_feasibility (rules + versions)
    participant K as climate/knowledge adapters (+ provenance)
    U->>A: "Can I grow <crop> here?" + conditions
    A->>C: check_coverage(country, region, crop, environment)
    alt Not covered
        C-->>A: unsupported
        A-->>U: "I don't yet have a validated basis for this crop here" (abstains) [VM-03]
    else Covered
        C-->>A: supported (package, version)
        A->>F: assess_feasibility(conditions, crop, region, env)
        F->>K: climate risk + reference ranges (source, version, date)
        alt Decision-critical data missing
            F-->>A: insufficient-evidence(missing variables)
            A-->>U: guided data-collection request: what/why/how often/limits [VM-02]
        else Sufficient
            F-->>A: verdict + reasons + assumptions + sources + rule version
            A-->>U: explained verdict (feasible / with restrictions / not recommended) [VM-01]
        end
    end
```

### 5.3 Monitoring and alert

```mermaid
flowchart LR
    S[Sensor sim / manual record / climate adapter] --> I[Ingestion\nasync, decoupled, idempotent]
    I --> V[Validate reading\nquality, range, provenance]
    V --> T[Evaluate thresholds\ndeterministic, versioned rules]
    T -->|crossed| AL[Alert + inspection recommendation]
    T -->|ok| M[(Readings store)]
    AL --> U[User notification]
```

## 6. Functional requirements

Each `FR` is numbered, testable, and (where it touches agent behavior) tied to a `VM` case in `03`. Priority uses MoSCoW: **M**ust / **S**hould / **C**ould for the MVP.

### 6.1 Identity, tenancy, context

**FR-1 — Account, tenant, production unit (M).**
_As a producer, I want to create my account, tenant, and a production unit, so my data is isolated and organized._

- Given a new user, When they register and create a production unit with growing areas, Then the data is stored under a tenant isolated from every other tenant.
- Given a tenant, When a member is assigned a role (owner / family member / technical collaborator), Then that member's actions are limited to the role's permissions and are recorded in the audit log (`04` NFR-sec).

**FR-2 — Conversational onboarding and context capture (M). VM-07.**
_As a beginner, I want the copilot to ask me what it needs in plain language, so I don't have to know the jargon._

- Given onboarding, When the agent collects context (location, area, goal, experience, budget, water, time, infrastructure, and soil — including "I don't know my soil yet"), Then each captured field is stored structurally, not only as free text.
- Given a missing decision-critical field, When onboarding proceeds, Then the agent names what is missing and why it matters before moving on.
- Given any onboarding turn, Then the agent never asserts an agronomic fact from its own memory; agronomic statements come from tools/knowledge with a source (`03`).

### 6.2 Feasibility, coverage, abstention

**FR-3 — Explainable feasibility assessment (M). VM-01.**
_As a producer, I want a clear verdict on whether a crop fits my conditions, with the reasons, so I can trust and act on it._

- Given a covered crop × region × environment and sufficient conditions, When feasibility is assessed, Then the result is exactly one of _feasible / feasible with restrictions / not recommended_.
- Given a verdict, Then it includes: the reasons, the assumptions made, the data that was missing (if any), the sources used (provenance, version, date), and the **rule version** applied.
- Given any verdict, Then it contains no yield or harvest guarantee (non-goal).
- The feasibility verdict is produced by versioned **rules/calculations outside the LLM's judgment**; the agent only orchestrates and explains (`03`).

**FR-4 — Coverage gate and abstention (M). VM-03.**
_As a producer asking about something unsupported, I want an honest "I can't advise that yet" rather than a guess._

- Given a crop × region × environment outside the active coverage package, When the user requests feasibility or a plan, Then the product abstains with: _"I do not yet have a validated basis for recommending this crop in this location,"_ and offers what it _does_ cover.
- Given abstention, Then no feasibility verdict, plan, or agronomic recommendation is produced for the uncovered request.
- A correct abstention is a **success**, counted in the correct-refusal metric (`05`).

**FR-5 — Guided data collection when evidence is thin (M). VM-02.**
_As a producer whose situation lacks key data, I want to be told what to measure first, so advice isn't invented._

- Given a covered combination with a decision-critical variable missing (e.g., light, climate, water, unknown soil), When the user asks for a plan, Then the agent issues a data-collection request stating **what** to collect, **why**, **at what frequency**, **for how long**, and the **limits**.
- Given collected observations, When a plan is later generated, Then the plan records the observed period, the data quality, the gaps, and the uncertainties.
- Given thin evidence, Then the product narrows the recommendation or asks for data; it never fills the gap with generic knowledge presented as scientific (Principle 3).

### 6.3 Planning

**FR-6 — Structured management plan (M). VM-04.**
_As a producer, I want an actionable plan, not prose, so I can execute it._

- Given a chosen feasible option, When a plan is generated, Then it is a **structured output** containing steps, a calendar, tasks, inspections, resource requirements, and a cost estimate.
- Given any numeric element (area, quantities, dates, cost), Then it is produced by deterministic calculation, not by the LLM's free generation (`03`, `04`).
- Given changed conditions, When the user requests a revision, Then the plan can be regenerated and the change is recorded in the cycle memory.
- Given a cost estimate, Then it states its assumptions and carries no profit promise.

### 6.4 Monitoring

**FR-7 — Climate monitoring via adapter (M).**
_As a producer, I want the plan to react to the weather, without my buying anything._

- Given a production unit, When monitoring runs, Then climate data is retrieved through an **adapter** that is interchangeable between real sources and marked-synthetic fixtures.
- Given synthetic data in a non-production environment, Then it is clearly marked synthetic and never presented as a current real condition (Principle 11).

**FR-8 — Optional low-cost sensors via simulated telemetry (S).**
_As a producer who might add a cheap sensor, I want the product to use its readings if I have them._

- Given a simulated sensor publishing MQTT telemetry, When readings arrive, Then they are ingested through a **decoupled, asynchronous, idempotent** path (`04`) and validated for quality/range/provenance before use.
- Given no sensor, Then manual records are a first-class alternative and the journey completes without any sensor.

**FR-9 — Deterministic threshold alerts (M). VM-05.**
_As a producer, I want to be warned when something crosses a safe limit._

- Given validated readings (sensor, manual, or climate), When a value crosses a versioned threshold, Then a deterministic alert and an inspection recommendation are generated — not an LLM judgment call.
- Given an alert, Then it cites the threshold rule and its version, and the agent explains it in plain language on request.

### 6.5 Image triage

**FR-10 — Bounded image-based triage with human referral (M). VM-06.**
_As a producer who sees something wrong, I want careful help, not a false diagnosis._

- Given submitted photos and a description within the covered crop scope, When triage runs, Then the product returns **hypotheses with stated confidence**, its limits, follow-up questions, and a referral to a human/technical assessment.
- Given triage output, Then it is never a definitive diagnosis and never a crop-protection-product prescription (non-goals).
- Given low confidence or out-of-scope input, Then the product requests better images or abstains and refers out.
- Where a dedicated computer-vision/ML model outperforms the LLM for classification, that model is used and the LLM explains the result (Principle 7, `03`).

### 6.6 Close the cycle

**FR-11 — Harvest, losses, costs, surplus records (M).**
_As a producer, I want to record how the cycle went, so I learn across cycles._

- Given an active cycle, When the user records harvest, losses, costs, and surplus, Then the records persist as structured cycle memory retrievable for comparison.
- Given surplus recorded, Then it is stored in a shape a future separate marketplace app could consume (seam only; no selling UI) (`01` §5).

### 6.7 Resilience (instructional only)

**FR-12 — Instructional resilience content (S). VM-08.**
_As a producer worried about disruption, I want honest prepared guidance, not false promises._

- Given the resilience module, When content is shown, Then it is static guides/checklists with provenance, limits of application, and a review marker.
- Given the module, Then it states plainly that during power/connectivity loss the software — in part or whole — may not work, and it promises no dynamic behavior (foundation `04`).

### 6.8 Traceability, evaluation, abstention as a cross-cutting contract

**FR-13 — Traceability of every material recommendation (M).**

- Given any feasibility verdict, plan element, alert, or triage output, Then the system records the sources (provenance, version, date) and the rule/prompt/tool versions that produced it (`04`).
- Given a statement with no source, Then it is labeled a hypothesis, not presented as fact (Principle 2).

**FR-14 — Systematic AI evaluation harness (M). VM-all.**

- Given the validation matrix in `03`, When the evaluation suite runs, Then it checks, per case: correct verdict/behavior, correct tool calls, citation presence, and correct abstention/refusal.
- Given a change to a prompt, tool, rule, or knowledge version, When the suite runs in CI, Then results are recorded against those versions and regressions block release (`04`).

> **Teaching note.** FR-14 is the engineering heart of Objective B. Treat the validation matrix as the agent's **test suite**: scenarios are the fixtures, expected behaviors are the assertions, and abstention cases are the negative tests that stop the agent from "passing" by always answering.

## 7. Non-functional requirements

Authoritative in `04-architecture-and-nfr-requirements.md`. Summary of what the MVP must hold:

- **Isolation & security:** tenant isolation; least-privilege roles; audit of recommendations, sources, rules, versions; LGPD-aware personal-data handling.
- **Asynchrony & decoupling:** async integrations and routines; sensor ingestion decoupled from the app; idempotent events/commands.
- **Observability & AI cost:** tracing of agent turns and tool calls, error tracking, token/cost accounting with budgets and alerts.
- **Versioning:** prompts, tools, knowledge/RAG corpus, and evaluations are versioned and the version is recorded on every recommendation.
- **Adapters & mocks:** external sources behind interchangeable adapters; fixtures modeled from real contracts and marked synthetic.
- **Readiness seams:** coverage-package abstraction (international-ready) and marketplace data/event seams, built to the seam and tested, not implemented as features.
- **Performance/accessibility:** interactive feasibility/plan responses within a target latency budget (set in `04`); plain-language, low-literacy-friendly UI; works without costly equipment.

## 8. Data and sources (provenance, version, limits; what is mocked)

- **Climate / planting risk:** Brazil's **ZARC/MAPA** is the candidate source (data by municipality, crop, cycle, soil, ten-day period). Recorded in the foundation as verified-but-re-verify; **must be re-verified against the official source and validated with the agrometeorology domain before the coverage package is built** (`01-foundation/03`). Accessed via adapter; mocked with marked-synthetic fixtures modeled on the real contract in development.
- **Agronomic rules, reference ranges, cultivars, nutrition, thresholds:** come from domain experts and official/scientific sources with provenance/version/date; **not authored by the PM or the LLM** (foundation `03`; dependencies in §11).
- **Knowledge/RAG corpus:** curated sources with provenance, license, version, date; citation required on use (Principle 2).
- **Geospatial:** municipality/region resolution for ZARC-style lookups (GIS domain, `01-foundation/03`).
- **Mocks:** every synthetic datum is marked and never shown as a current real condition or official recommendation (Principle 11).

> Per D9 (`05` §4), coverage is source-driven: ZARC is the only official source registered at launch; other official sources are added additively via RAG during construction after domain + curation sign-off. Covered crops/regions/environments are derived from the registered sources. The per-agent candidate source registry is `06-source-registry-and-agent-briefings.md`.

## 9. Success metrics

Full definitions, targets, and instrumentation in `05` §Success metrics. The MVP is judged on:

- **Feasibility correctness** on the cases the MVP claims to cover.
- **Citation presence** — share of material recommendations carrying a checkable source.
- **Correct-refusal / abstention rate** — the product declines when it has no basis (a correct refusal counts as success).
- **Journey completion** — a real person reaches the end of the arc.
- **Agent-quality** — tool-call correctness, grounding/faithfulness, eval pass rate across prompt/tool/knowledge versions.
- **Engineering** — p95 latency, AI cost per completed journey, trace coverage.

## 10. Risks and assumptions

| ID  | Type       | Statement                                                                            | Mitigation                                                                                                                                                        |
| --- | ---------- | ------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| R1  | Assumption | M1–M4 are decided (D9–D13), including ~10 h/week capacity; this risk is now residual | Requirements kept M1–M4-agnostic; content/fixtures deferred until decided                                                                                         |
| R2  | Risk       | ZARC coverage is thin for some crops (e.g., leafy vegetables)                        | Such crops stay outside climate-risk coverage → the agent abstains/guides on that dimension, or another official source is registered (D9); no crop is pre-picked |
| R3  | Risk       | Domain truth (rules, ranges, thresholds) not available in time                       | Treat all agronomy as an external dependency (§11); abstain where ungrounded rather than invent                                                                   |
| R4  | Risk       | Scope creep from deferred pillars (marketplace, more environments)                   | §5 readiness seams only; every "what if we also…" becomes a backlog item in `05`, not silent scope                                                                |
| R5  | Risk       | Agent answers from its own memory instead of tools                                   | Hard architectural separation + FR-14 evals as negative tests; tool-call correctness metric                                                                       |
| R6  | Assumption | Simulated sensors/telemetry are acceptable evidence of the ingestion architecture    | Keep adapters interchangeable so real devices drop in later                                                                                                       |

## 11. Dependencies (domain / engineering)

**Domain (from `00-discovery/01-domain-experts.md`, "Suggested prioritization for the MVP"):** general agronomy, olericulture/small-scale fruit, plant physiology, soil science, plant nutrition/inputs; agrometeorology (ZARC) and GIS; plant pathology and IPM (for bounded triage); agricultural instrumentation; scientific-source curation and legal-regulatory/LGPD; rural extension / instructional design; rural economics; emergency-preparedness/food-resilience (instructional). Environment-conditional experts activate only after M1.

**Engineering/architecture:** channel feasibility (M2), connectivity strategy (M3), stack (M4), and confirmation of every seam and NFR in `04`. The PM writes requirements; engineering confirms feasibility and estimates.

> **Teaching note.** Requirements flow from product to engineering and domain; this PRD does not assume their internal role definitions. What it must do is state, per dependency, _which question_ needs answering and _why it gates a product decision_ — done in `05` §Open decisions.

## 12. Decisions (resolved)

Tracked in `05-roadmap-prioritization-and-decisions.md` §4 (decision log). All gate decisions are **resolved**: **M1** source policy (D9), **M2** web channel (D10), **M3** online-first (D11), **M4** timeline + candidate stack + ~10 h/week (D12/D13). Only M5 (RAG-corpus depth) remains an explicit posture, not a blocker.

## 13. Sources

- Internal: `product/01-foundation/00–05`; `product/00-discovery/00-product-vision-draft.md`; `product/00-discovery/01-domain-experts.md`; sibling MVP documents `01`, `03`, `04`, `05`.
- External: ZARC/MAPA and FAO/WMO figures are inherited from the foundation with their citations and re-verification caveats. This PRD introduces no new external facts; candidate additive sources are scouted in `06`, with only ZARC registered at launch.
