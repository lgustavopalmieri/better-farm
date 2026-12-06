# MVP — Definition and scope

> This document fixes _what the MVP is_, _what it is for_, and _where its boundary runs_. The detailed build contract lives in the sibling documents:
>
> - `02-mvp-prd.md` — product requirements (flows, functional requirements, acceptance criteria).
> - `03-ai-agent-spec-and-validation-matrix.md` — the agentic-AI surface and how its behavior is validated.
> - `04-architecture-and-nfr-requirements.md` — robust-architecture and non-functional requirements.
> - `05-roadmap-prioritization-and-decisions.md` — sequencing, prioritization, decision log, open decisions.
>
> Inputs: `product/01-foundation/` (00–05) for the ideal product; `product/00-discovery/` for origin, raw MVP material, and domain grounding.

## 0. Scope status

**Closed.** All gate decisions (M1–M4) are resolved (see `05` §4 decision log, D9–D13); these six documents define the MVP scope and are ready to hand to architecture. What remains — populating the validation matrix, deepening per-topic sources, and defining entities, prompts, tools, and agents — belongs to the architecture and implementation phases, not to scope.

## 1. The MVP has two objectives, and they reinforce each other

This MVP is simultaneously a **product slice** and an **engineering/AI-engineering showcase**. Both are first-class; neither is decoration.

**Objective A — Product (from the foundation).**
Prove **one complete, trustworthy journey** of better-farm end to end, for a single Brazilian smallholder context, honestly — the foundation's Horizon 1. Depth first, breadth never.

**Objective B — Academic / engineering (from the discovery's "Origin and purpose").**
Serve as the capstone MVP for an **MBA in Software Engineering with AI**, built to explore, in depth and on a real problem:

- **Agentic AI** — an LLM orchestrator that conducts the journey through tools, RAG, guardrails, abstention, and a systematic evaluation harness.
- **Robust software architecture and engineering** — multi-tenancy, asynchronous processing, decoupled sensor ingestion, observability and AI-cost control, versioning of prompts/tools/knowledge/evaluations, idempotency, and adapter-based integrations.

These are not in tension. The foundation's defining decision — _the language model is the interface, orchestrator, and explainer, never the source of agronomic truth_ — is itself a rich agentic-AI and architecture problem. Building the product honestly **is** the engineering showcase.

> **One-sentence value outcome (the MVP's definition of done):**
> A real Brazilian smallholder completes the arc _decide → plan → grow/monitor → close the cycle_ for one covered crop in one covered region and environment, with every recommendation showing its sources, limits, and the rule version behind it — and the product correctly **abstaining** when it has no validated basis — all running on an architecture that is multi-tenant, observable, evaluated, and ready (not built) for the marketplace and for international coverage.

> **Teaching note (PM ↔ engineering bridge).** Objective A is the _acceptance test_ for the product; Objective B is the _architecture fitness function_. A feature is "done" only when it passes both: it moves a real user through the journey **and** it was built on the seams that let the product scale, internationalize, and grow a marketplace later without a rewrite.

## 2. Why this reframing (discovery → foundation → MVP)

The foundation deliberately contains **no MVP material** and says nothing about the MBA; it describes the ideal product only. The MBA learning goal lives in the discovery. The MVP phase is where the two meet. Three consequences:

1. **The MBA objective is re-elevated here.** It shapes scope choices (favor slices that exercise agentic AI and architecture) without expanding the product's user-facing promise.
2. **Marketplace and international expansion change posture, not MVP membership.** The foundation promoted both from "tentative / out" (discovery) to **core pillars of later horizons**. For the MVP they remain **out as built features** but become **in as architectural readiness** — see §5.
3. **Discovery's rich MVP material is kept, refined, or dropped against the foundation** — see §6.

## 3. What the MVP proves (the one journey)

```mermaid
flowchart LR
    A[Onboard & context\nunit, conditions, goal] --> B[Feasibility\nfeasible / with restrictions / not recommended\n+ reasons, missing data, sources]
    B --> C{Evidence\nsufficient?}
    C -- no --> D[Guided data collection\nwhat, why, how often, limits]
    D --> B
    C -- yes --> E[Plan\nsteps, calendar, tasks, inspections,\nresources, cost estimate]
    E --> F[Grow & monitor\nclimate adapter + optional sensors\n+ manual records → alerts]
    F --> G[Image triage\nhypotheses, limits, human referral\n— never a diagnosis/prescription]
    E --> H[Close the cycle\nharvest, losses, costs, surplus → memory]
    F --> H
    B -.->|no validated basis| X["Abstains:\n'I don't yet have a validated\nbasis for this crop here'"]
```

Alongside the journey, the MVP includes an **instructional-only resilience module** (static guides and checklists, honest about what software cannot do during an outage) and a **systematic AI evaluation harness** that proves the agent behaves as specified, including when it must refuse.

## 4. Scope — in / out / non-goals

### 4.1 In scope (built in the MVP)

| #   | Capability                                                                                                                                                                          | Foundation anchor          |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- |
| S1  | Account, tenant, production unit, growing area; simple roles (owner, family member, technical collaborator)                                                                         | Principle 10; discovery §7 |
| S2  | Conversational onboarding that captures conditions and goal, and names what is missing                                                                                              | `01` journey step 1        |
| S3  | Explainable **feasibility assessment** (feasible / with restrictions / not recommended) with reasons, assumptions, missing data, sources, and rule version                          | `01`; `05` glossary        |
| S4  | **Coverage gate → abstention**: outside the covered country × region × crop × environment, the product says it has no validated basis                                               | Principles 3, 4            |
| S5  | **Guided data collection** when evidence is thin: what/why/how often/limits, recording the period and data quality                                                                  | Principle 5                |
| S6  | **Management plan** as structured output: steps, calendar, tasks, inspections, resources, cost estimate                                                                             | `01`                       |
| S7  | **Monitoring**: climate via adapter (real or marked-synthetic), optional low-cost sensors via simulated MQTT telemetry, manual records as fallback; deterministic threshold → alert | `01`; discovery §10        |
| S8  | **Image-based triage** (limited scope): hypotheses, stated limits, follow-up questions, human referral — no definitive diagnosis, no pesticide prescription                         | Principle 6; non-goals     |
| S9  | **Close the cycle**: harvest, losses, costs, surplus; cross-cycle memory                                                                                                            | `01`                       |
| S10 | **Resilience module — instructional only**: static guides/checklists with provenance, limits, review                                                                                | `01`; foundation `04`      |
| S11 | **AI evaluation harness**: systematic evaluation of agent responses and tool calls, including abstention and correct-refusal cases                                                  | discovery §10              |
| S12 | **Traceability & audit**: every material recommendation records source, version, date, and the rule version applied                                                                 | Principles 2, 10           |

### 4.2 Out of scope for the MVP (deferred, not refused — see §5)

- Marketplace, payments, commercial intermediation, price/demand intelligence.
- International coverage packages (more than one country); more than the one chosen region/environment/system.
- Coverage of any crop in any place; all growing environments and systems at once.
- Dynamic resilience operation during power/connectivity outages; degraded modes.
- Physical operation of equipment / robotics.
- Deep per-environment monitoring beyond the single chosen environment.

### 4.3 Non-goals (durable refusals, inherited from foundation `05`)

These never become true, MVP or later:

- A generic agricultural chatbot answering from the model's own memory.
- An authority that settles agronomy by opinion.
- A source of yield or harvest **guarantees**.
- A machine that turns a photo into a definitive diagnosis.
- An automatic prescriber of crop-protection products.
- An autonomous operator of equipment without human authorization, supervision, and audit.
- A system that presents mocks, or traditional knowledge, as current scientific fact.

> **Teaching note.** "Out of scope" and "non-goal" are different kinds of "no." Out of scope is _not now_ (it has a home in a later horizon). A non-goal is _not ever_ (it is a refusal that protects the product's trust). Confusing the two is how MVPs rot: a deferred pillar gets silently dropped, or a refusal gets silently relaxed. Keep them in separate lists on purpose.

## 5. Honored-but-deferred pillars — architecture readiness without building

Because the foundation made these **core** and the MBA objective rewards **robust architecture**, the MVP must not _preclude_ them. "Ready" here means seams exist and are tested at the seam, not that the feature is built. Feasibility of each seam is confirmed with engineering (see `04`).

| Pillar                                                                           | MVP builds                    | MVP prepares (seam)                                                                                                                                                                                       | Guardrail                                                          |
| -------------------------------------------------------------------------------- | ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| **Marketplace** (`better-farm-marketplace`, separate app, full data integration) | Nothing user-facing           | Domain model and domain events that a separate app could consume (harvest, surplus, cost already recorded); no shared marketplace schema invented                                                         | No selling/trading/price UI; no profit claims                      |
| **International coverage**                                                       | One Brazil coverage package   | The **coverage-package abstraction** (divisions, language/units/timezone/calendar, source registry, adapters, crops/rules, regulations, tests, review points); no Brazil rule hardcoded into generic code | Only the one validated package is active; everything else abstains |
| **More environments/systems**                                                    | One chosen environment/system | Environment and growing-system as first-class model entities, parameterizing feasibility/plan/monitoring                                                                                                  | Conditional domains for other environments stay dormant            |
| **Dynamic resilience / degraded modes**                                          | Instructional content only    | Content carries provenance, limits, review; no dynamic promise                                                                                                                                            | Explicit statement that software may not work in an outage         |
| **Physical operation / robotics**                                                | Nothing                       | Nothing beyond human-in-the-loop framing already required by Principle 6                                                                                                                                  | No autonomous action                                               |

> **Teaching note.** This is the "global architecture from the start" line made concrete. The engineering discipline being demonstrated is _designing to a stable seam_ (an adapter, an event, an abstraction boundary) so that a future, large piece of work plugs in rather than forcing a rewrite — the same reason you code to an interface, not an implementation.

## 6. Discovery material — carried, refined, or dropped against the foundation

This answers the directive to _lapidar / incluir / excluir_ the discovery content using the foundation.

| Discovery item                                                                                                                                                                                                                                      | MVP decision              | Rationale (foundation anchor)                                                                                                                                                           |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| One complete reliable journey; Brazil; one region/environment/system; small crop set (§10)                                                                                                                                                          | **Carry**                 | Matches Horizon 1 exactly (`04`)                                                                                                                                                        |
| Explainable feasibility; guided data collection; structured plan; tasks/inspections; climate adapter; MQTT telemetry simulation; limited image triage; records of production/costs/surplus; systematic AI evaluation; instructional-only SHTF (§10) | **Carry**                 | All are Horizon-1 capabilities in `01`                                                                                                                                                  |
| "LLM is not the source of agronomic truth"; list of responsibilities kept outside LLM judgment (§4)                                                                                                                                                 | **Carry, elevate**        | This is the foundation's defining decision (`01`) and the core of Objective B                                                                                                           |
| Marketplace / payments out of MVP (§10)                                                                                                                                                                                                             | **Refine**                | Still out as a feature, but now a core pillar → add architecture readiness (§5), foundation `04`                                                                                        |
| "Brazil first, prepared for the world"; international as possible future study (§5, §11)                                                                                                                                                            | **Refine**                | Foundation `03`/`04` confirms international as a core direction → MVP keeps one package but builds the coverage-package abstraction                                                     |
| Norway as "maybe only an architecture study" (§11)                                                                                                                                                                                                  | **Drop as a question**    | Foundation settles the ambiguity: international is confirmed, delivered per validated package; no second package in the MVP, so Norway is simply a future package, not an open question |
| MBA / applied-AI-engineering origin (§Origin and purpose)                                                                                                                                                                                           | **Re-elevate**            | Absent from the foundation (product-only); it is the MVP's Objective B                                                                                                                  |
| Animals as future domain (§8)                                                                                                                                                                                                                       | **Drop from MVP**         | Foundation `02`/`04` keeps animals a future possibility, not a commitment                                                                                                               |
| Domain-expert prioritization for the MVP (`01-domain-experts.md`)                                                                                                                                                                                   | **Carry as dependencies** | Drives the dependency list in `02-mvp-prd.md` §11                                                                                                                                       |

## 7. Users (summary; full scenarios in `02-mvp-prd.md`)

Brazilian small-scale and family farmers and beginners producing for own consumption, local sale, or both. The same journey must carry a **nervous beginner** and an **experienced grower**. No assumed technical training, no costly equipment, a low-cost path always open (manual records, optional sensors). Large farms and agribusiness are not the audience.

Simple roles for the MVP: **owner**, **family member**, **technical collaborator** (e.g., a rural-extension agent helping a tenant).

## 8. Gate decisions (resolved)

These four gate decisions are now **resolved** (decision log `05` §4, D9–D13). The other documents were written to stay valid regardless; only content and fixtures depend on them.

| ID  | Gate decision                                                         | Resolution                                                                                                                                                                                          | Decided by                                |
| --- | --------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| M1  | Trusted-source policy (which official sources each agent may consume) | **ZARC as first/only official source at launch, additive via RAG**; covered crops/regions/environments are _derived from_ registered sources, not pre-picked (reframed 2nd pass — see `05` §M1, D9) | Operator (policy) + agrometeorology (fit) |
| M2  | Primary channel                                                       | **Responsive web app**, chat-centric, as the architecture/agent showcase surface — **decided (D10)**                                                                                                | Operator + engineering                    |
| M3  | Limited-connectivity strategy                                         | **Online-first with graceful degradation**; manual records as fallback; full offline out of scope — **decided (D11)**                                                                               | Operator + engineering                    |
| M4  | Timeline, weekly availability, stack                                  | **Dec 2026–Sep 2027** (D12); stack = candidate palette, architect maps placement (D13); **~10 h/week**                                                                                              | Operator + engineering                    |

## 9. Inherited principles

All twelve foundation principles (`05`) apply unchanged. The four that most shape MVP acceptance: **evidence over opinion (1)**, **traceability (2)**, **abstention over improvisation (3)**, **progressive explicit coverage (4)**. Every functional requirement in `02` is written so these can be pointed at when scope is argued.

## 10. Sources

- Internal: `product/01-foundation/00–05`; `product/00-discovery/00-product-vision-draft.md` (§4, §5, §7, §8, §10, §11, "Origin and purpose"); `product/00-discovery/01-domain-experts.md`.
- External factual claims (FAO/WMO, ZARC/MAPA) are inherited from the foundation with their citations and their re-verification caveats; this document introduces no new external facts. Per D9 (`05` §4), MVP coverage is source-driven: ZARC is the only official source registered at launch, additive via RAG during construction (candidate registry in `06`); covered crops are derived from registered sources, not asserted by the PM.
