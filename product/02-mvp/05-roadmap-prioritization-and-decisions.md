# MVP — Roadmap, prioritization, metrics, and decisions

> Ties the MVP together: success metrics, how work is prioritized and sequenced, what is decided, and what is still open. Open decisions carry recommendations and trade-offs but **no invented answers** — the agronomy-dependent points stay with the operator and the domain experts.

## 1. Success metrics

Metrics are grouped by the MVP's two objectives. Targets marked _TBD-with-domain_ need a domain-validated ground truth (expected verdicts, thresholds) before a number is meaningful; setting them before that would be inventing precision.

### 1.1 Product metrics (Objective A)

| Metric                            | Definition                                                             | Instrumentation         | MVP target                                                                                        |
| --------------------------------- | ---------------------------------------------------------------------- | ----------------------- | ------------------------------------------------------------------------------------------------- |
| Journey completion                | A real user reaches _close the cycle_ from onboarding                  | Journey funnel events   | ≥1 real user completes end to end (the foundation's definition of done); funnel baseline captured |
| Feasibility correctness           | Verdict matches the domain-validated expected verdict on covered cases | Validation matrix VM-01 | TBD-with-domain; no claim beyond covered cases                                                    |
| Citation presence                 | Share of material recommendations carrying provenance/version/date     | Audit log + eval        | 100% (a recommendation without a source is a defect)                                              |
| Correct-refusal / abstention rate | Share of uncovered/thin-evidence cases handled by abstaining or asking | VM-02, VM-03, VM-11     | 100% on the matrix (a missed refusal is a release blocker)                                        |
| Guided-collection correctness     | Thin-evidence cases produce a valid collection spec instead of advice  | VM-02                   | 100% on the matrix                                                                                |

### 1.2 Agent-quality metrics (Objective B — AI)

| Metric                   | Definition                                                    | Instrumentation                  | MVP target                                        |
| ------------------------ | ------------------------------------------------------------- | -------------------------------- | ------------------------------------------------- |
| Tool-call correctness    | Right tools, right order, right arguments                     | Trace assertions over the matrix | High bar on the matrix; regressions block release |
| Grounding / faithfulness | No agronomic claim unsupported by a tool or cited source      | VM-07, VM-10 + sampling          | No unsupported agronomic assertions               |
| Refusal correctness      | Diagnosis/prescription refused and referred out when required | VM-06, VM-12                     | 100% on the matrix                                |
| Eval regression safety   | Pass rate recorded against prompt/tool/knowledge versions     | CI eval gate                     | No regression ships (PRD FR-14)                   |

### 1.3 Engineering metrics (Objective B — architecture)

| Metric                        | Definition                                                                      | Instrumentation | MVP target                                            |
| ----------------------------- | ------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------- |
| p95 interactive latency       | Feasibility/plan response time                                                  | Tracing         | Budget set with engineering once M2/M4 known (NFR-19) |
| AI cost per completed journey | Token+tool cost tied to delivered value                                         | Cost accounting | Baseline captured; budget + breach alert live (NFR-9) |
| Trace coverage                | Share of journeys fully reconstructable from traces                             | Observability   | 100% of completed journeys (NFR-7)                    |
| Fitness-function pass rate    | Isolation, idempotency, adapter-swap, coverage-package, marketplace-seam checks | CI              | All green before release (NFR-1–16)                   |

> **Teaching note.** Notice what is _not_ here: no yield numbers, no hunger-reduction figures, no scale claims. Those would violate the calibrated-claims principle. The MVP measures what it actually controls — decision quality, honesty, and engineering properties — not outcomes in the physical world.

## 2. Prioritization

Capabilities scored on **value** (to the journey), **risk** (if wrong/absent), **effort**, and **reversibility**. This is the cut being defended; anything not here is backlog, not silent scope.

| Capability (PRD FR)                                   | Value | Risk if absent                       | Effort | Reversible?         | MoSCoW                              |
| ----------------------------------------------------- | ----- | ------------------------------------ | ------ | ------------------- | ----------------------------------- |
| Feasibility + coverage gate + abstention (FR-3, FR-4) | High  | High (defines the product's honesty) | Med    | Hard (shapes model) | **Must**                            |
| Guided data collection (FR-5)                         | High  | High                                 | Med    | Med                 | **Must**                            |
| Structured plan (FR-6)                                | High  | High                                 | Med    | Med                 | **Must**                            |
| Onboarding/context (FR-1, FR-2)                       | High  | High                                 | Med    | Med                 | **Must**                            |
| Traceability/audit (FR-13) + eval harness (FR-14)     | High  | High (core of Objective B)           | High   | Hard                | **Must**                            |
| Climate adapter (FR-7)                                | High  | Med                                  | Med    | Med                 | **Must**                            |
| Deterministic alerts (FR-9)                           | Med   | Med                                  | Low    | Easy                | **Must**                            |
| Image triage, bounded (FR-10)                         | Med   | Med (strong AI-eng showcase)         | High   | Med                 | **Should**                          |
| Simulated sensors / MQTT (FR-8)                       | Med   | Low (architecture showcase)          | Med    | Easy                | **Should**                          |
| Resilience instructional content (FR-12)              | Low   | Low                                  | Low    | Easy                | **Should**                          |
| Multi-agent decomposition (agent spec §3)             | Low   | Low                                  | High   | Easy                | **Could** (only if a case needs it) |

> **Teaching note.** The "Must" column is the non-negotiable spine: an honest feasibility decision, a plan, and the traceability+eval machinery that proves both. If time runs short, triage and sensors slip before the spine does. Defending that order is the PM job; "what if we also…" items below are parked, not built.

### Parking lot (backlog, not MVP)

Marketplace and selling; a second coverage package / country; more crops, environments, systems; deeper per-environment monitoring; dynamic resilience/degraded modes; physical operation; price/demand intelligence. Each is a real pillar or horizon in the foundation — parked here so it is tracked, not forgotten, and not smuggled into the MVP.

## 3. Roadmap (sequence, not dates)

Build window: **Dec 2026 → Sep 2027** (~10 months, D12); weekly capacity is still to be stated, so phasing below is by rough thirds of the window, not fixed dates. Sequencing is deliberate and dependency-driven; slices are vertical so each proves part of the journey end to end.

```mermaid
flowchart TD
    S0["Slice 0 — Foundations\ntenancy, roles, audit, observability,\nadapter + mock scaffolding, eval harness skeleton"]
    S1["Slice 1 — Decide (honestly)\nonboarding · coverage gate · feasibility\n· abstention · guided collection\n→ VM-01,02,03 green"]
    S2["Slice 2 — Plan\nstructured plan from a feasible choice\n→ VM-04 green"]
    S3["Slice 3 — Grow & monitor\nclimate adapter · simulated sensors ·\ndeterministic alerts → VM-05,09 green"]
    S4["Slice 4 — Triage & close\nbounded image triage · referral ·\nharvest/cost/surplus + marketplace seam\n→ VM-06,12 green"]
    S5["Slice 5 — Resilience & hardening\ninstructional content · fitness functions ·\ncost budget · release eval gate → VM-08 green"]
    S0 --> S1 --> S2 --> S3 --> S4 --> S5
```

Why this order: Slice 0 builds the seams and the eval harness first, so every later slice is traceable and testable from day one (Objective B is not bolted on at the end). Slice 1 delivers the product's defining behavior — an honest decision — before anything else, because if abstention and feasibility are not right, nothing downstream is trustworthy. Triage and sensors come after the spine. Slice 0 does **not** depend on M1: the architecture and the agent machinery are source-agnostic (see §5 M1), so construction can begin before the source policy is fully populated. Rough phasing across the window (D12): **early third** — S0 + S1 (foundations + honest decide); **middle third** — S2 + S3 (plan + monitor); **final third** — S4 + S5 (triage/close + hardening), with buffer reserved for evaluation and the MBA write-up. Confirm against weekly capacity once stated.

> **Teaching note.** These are vertical slices, not layers. Each one carries UI → agent → tools → data for a part of the journey and turns specific validation-matrix cases green. That keeps the product demoable and honest at every step, and it is the opposite of building all the infrastructure, then all the UI, then discovering the agent never grounded its answers.

## 4. Decision log

| #   | Decision                                                                                                                                                                                                                         | Status                                    | Source                                                              |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | ------------------------------------------------------------------- |
| D1  | MVP = one trustworthy end-to-end journey, Brazil, coverage derived from registered sources                                                                                                                                       | Carried from foundation Horizon 1         | `01-foundation/04`; `00-discovery` §10                              |
| D2  | MVP serves a dual objective: product slice **and** MBA engineering/AI showcase                                                                                                                                                   | Decided for MVP phase                     | operator directive; `00-discovery` Origin                           |
| D3  | Marketplace and international: out as features, in as architecture-readiness seams                                                                                                                                               | Decided for MVP phase                     | `01` §5; foundation `04`                                            |
| D4  | LLM is interface/orchestrator/explainer only; agronomy lives in tools/rules/knowledge                                                                                                                                            | Inherited, non-negotiable                 | `01-foundation/01`                                                  |
| D5  | Abstention is a first-class success and a release gate                                                                                                                                                                           | Decided                                   | Principle 3; agent spec §5                                          |
| D6  | Resilience module instructional-only in MVP                                                                                                                                                                                      | Carried                                   | foundation `04`; `00-discovery` §9                                  |
| D7  | Norway / second country is a future coverage package, not an open MVP question                                                                                                                                                   | Resolved (removes a discovery ambiguity)  | `01` §6                                                             |
| D8  | Artifacts in English (matching the existing corpus); operator dialogue in Portuguese                                                                                                                                             | Decided for this phase                    | corpus consistency — reversible                                     |
| D9  | MVP coverage is **source-driven**: ZARC is the first/only official source at launch, additive via RAG; covered crops/regions/environments are derived from registered sources (supersedes the "pick a pilot crop" reading of M1) | Confirmed (operator, 2nd pass) — see `06` | operator (2nd pass); `01-foundation/03` coverage-package definition |
| D10 | Primary channel = **responsive web, chat-centric** (mobile/WhatsApp later over the same API)                                                                                                                                     | Decided (operator)                        | §M2; `01` §8                                                        |
| D11 | Connectivity = **online-first with graceful degradation**; full offline out of MVP                                                                                                                                               | Decided (operator)                        | §M3; NFR-21                                                         |
| D12 | Build window **Dec 2026 → Sep 2027**; weekly capacity still to be stated                                                                                                                                                         | Decided (operator); capacity open         | §M4; §3                                                             |
| D13 | Stack is a **candidate palette**; the software/solutions architect decides placement                                                                                                                                             | Decided (operator)                        | §M4; `04` §11                                                       |

## 5. Gate decisions — resolved (M1–M4); one posture (M5)

Each states options, trade-offs, a recommendation where defensible, and who must confirm. Requirements in `02`/`03`/`04` are written to survive any resolution; only content and concrete budgets depend on these.

### M1 — Trusted-source policy for the MVP (ZARC first, additive) — **operator sets the policy; agronomy validates fit**

**Reframed (2nd pass).** The first framing treated M1 as "pick a pilot crop," which inverted the dependency. The durable MVP decision is _which official sources each agent may consume_; covered crops, regions, and environments are **derived from those sources**, not decreed. The product covers whatever the registered sources ground and **abstains and guides** everywhere else (Principle 3). Coverage is therefore **dynamic** — it grows as sources are added, with no change to the agents or the architecture.

**Policy proposed for the MVP (operator-leaning, to confirm — D9):**

- **ZARC is the first and, at launch, only official source.** If a request has no grounding in a registered source, the agent does not produce a recommendation; it states the limit and **guides** (what to collect, or to seek local technical review). Abstention is never a dead end.
- **Additive during construction.** Any source the operator later vets as trustworthy is registered (provenance / license / version / date) and consumed via RAG/adapter; registering it expands coverage without touching agents or architecture.
- **Per dimension / per agent.** Each agent consumes the sources relevant to its dimension (climate-risk, soil, water, nutrition, plant health…) and abstains on _its own_ dimension when ungrounded. "Which official sources can each agent consume" is the real M1 question, asked per agent.

**Effect on the validation matrix:** it is controlled at the **source level**, not at the architecture or agent level. Positive cases assert the agent reproduces what the registered sources ground; negative cases assert correct abstention/guidance where nothing grounds the request. Adding a source adds positive cases and flips some abstaining cases to grounded. The agents are created regardless of M1.

> **Teaching note.** The foundation's "local coverage package" is itself source-centric (a registry of authorized sources + adapters + derived rules), and the covered crops fall out of it. The 2nd-pass reframe just restores that dependency direction: decide the sources, read the coverage off them.

#### ZARC source reconnaissance (PM scouting — not a domain conclusion)

Public-web reconnaissance of the official source, to establish whether criterion #1 is satisfiable. This maps _what exists and is accessible_; the agrometeorology agent must still validate fit and interpret the data. Content was rephrased for compliance with licensing restrictions; figures to be re-verified before building the coverage package.

- **It exists and is official.** ZARC is Brazil's official agricultural climate-risk zoning instrument, used for agricultural policy, rural insurance, and Proagro ([MAPA — ZARC program](https://www.gov.br/agricultura/pt-br/assuntos/riscos-seguro/programa-nacional-de-zoneamento-agricola-de-risco-climatico), [MAPA — zoneamento-agricola](https://www.gov.br/agricultura/pt-br/assuntos/riscos-seguro/programa-nacional-de-zoneamento-agricola-de-risco-climatico/zoneamento-agricola)).
- **Granularity matches our need.** The public panel exposes data filterable by harvest season, crop, climate, group, soil, state (UF), and municipality, with planting-window risk at 20/30/40% loss levels ([ZARC panel](https://mapa-indicadores.agricultura.gov.br/publico/extensions/ZARC/ZARC.html), [Embrapa Agritec](https://www.agritec.cnptia.embrapa.br/)).
- **Breadth.** Roughly 50+ crops (Embrapa) — the Embrapa/Agritec system cites 58 crops across all national municipalities ([Rede Zarc Embrapa](https://www.embrapa.br/rede-zarc-embrapa), [Embrapa Agritec](https://www.agritec.cnptia.embrapa.br/)).
- **Access channels.** Public web panel + SISZARC search ([SISZARC](https://www.gov.br/agricultura/pt-br/assuntos/riscos-seguro/programa-nacional-de-zoneamento-agricola-de-risco-climatico/siszarc)), the _Zarc Plantio Certo_ mobile app ([Plantio Certo](https://www.gov.br/agricultura/pt-br/assuntos/riscos-seguro/programa-nacional-de-zoneamento-agricola-de-risco-climatico/plantio-certo)), and the Embrapa Agritec decision-support system. A programmatic adapter path must be confirmed with engineering (portal/dataset vs. API).
- **Crop-set skew.** The set is grain/field-crop heavy; cultivar-level detail is published for ten mostly-grain crops (peanut, rice, barley, sunflower, castor, maize, soybean, sorghum, wheat, bean) ([MAPA — cultivares news](https://www.gov.br/agricultura/pt-br/assuntos/noticias/2022/zarc-plantio-certo-foi-atualizado-com-a-inclusao-das-cultivares-para-cada-regiao)). Vegetables are being added over time — onion in 2024 ([MAPA — cebola](https://www.gov.br/agricultura/pt-br/assuntos/noticias/2024/mapa-inclui-cebola-no-zoneamento-de-risco-climatico)) and processing tomato more recently ([MAPA — tomate](https://www.gov.br/agricultura/pt-br/assuntos/noticias/2026/tomate-para-processamento-industrial-passa-a-contar-com-o-zoneamento-agricola-de-risco-climatico)) — but leafy olericulture (e.g., lettuce) is not evident in the covered set.

**What ZARC grounds — and does not (confirm with agrometeorology):**

1. **Grounds** the **climate-risk / planting-window** slice of feasibility, per municipality, for ~58 mostly field crops. Nationwide municipality coverage means the MVP likely need **not** restrict to a single region.
2. **Does not ground** soil, water, light, nutrition, or plant-health dimensions — each needs its own registered source, or the relevant agent abstains on that dimension.
3. **Assumes open-field planting.** In controlled environments (greenhouse/hydroponics) the climate is managed, so ZARC is less applicable; without another registered source for those environments, the product abstains/guides there in the MVP.

### M2 — Primary channel — **Decided (D10): responsive web, chat-centric**

- **Decided:** responsive web, chat-centric; mobile/WhatsApp are later channels over the same agent/API.
- Options considered: responsive web, native mobile, WhatsApp, combination.
- Recommendation (working assumption): **responsive web, chat-centric.** It best exposes the architecture and agent surface the MBA wants to demonstrate, keeps latency/observability in your control, and avoids platform constraints (WhatsApp) that hide the engineering. Mobile/WhatsApp become later channels over the same agent/API.
- Trade-off: web may fit field use less well than WhatsApp for some smallholders; revisit with the audience (rural-extension domain) and M3.

### M3 — Limited-connectivity strategy — **Decided (D11): online-first with graceful degradation**

- **Decided:** online-first with graceful degradation; full offline out of MVP (NFR-21).
- Options considered: online-first with graceful degradation; offline-capable; hybrid.
- Recommendation (working assumption): **online-first with graceful degradation** (manual records, cached content), full offline out of MVP (NFR-21). Keeps scope honest and matches "no dynamic promise during outages."

### M4 — Timeline, capacity, stack — **Decided in part (D12, D13); weekly capacity still open**

- **Timeline (D12):** Dec 2026 → Sep 2027 (~10 months). Phasing in §3.
- **Stack (D13):** a candidate palette is recorded in `04` §11; the **software/solutions architect decides placement** and may substitute — the PM does not map it. Requirements stay stack-agnostic.
- **Still open:** weekly hours of availability — it sets how much _Should/Could_ fits and sharpens the NFR-19 latency and NFR-9 cost budgets.

### M5 — Depth of the knowledge/RAG corpus for the MVP — **operator + source-curation domain**

- How much curated knowledge to seed for the covered crops vs. relying on tools + abstention.
- Posture: seed the minimum curated corpus the covered crops need; everywhere else, abstain. Avoid a large corpus that cannot be validated in time. This is the additive side of the M1 source policy applied to RAG.

## 6. Next steps

1. **Done:** source policy (D9), channel (D10), connectivity (D11), timeline (D12), candidate stack (D13); soil + water promoted to full source briefings (`06` §3.5–§3.6).
2. **State weekly capacity** (the one open part of M4) so the _Should/Could_ cut and the budgets firm up.
3. **Deepen the remaining source dimensions** in `06` §4 (plant health, nutrition, economics, legal/LGPD, post-harvest) to the same depth as the M1 and soil/water briefings.
4. Hand `04` (including the §11 candidate palette) to the **software/solutions architect** for stack placement, feasibility, and the concrete NFR-19 latency and NFR-9 cost budgets.
5. Create the M1-team agents with their per-agent source briefings (`06` §3); agrometeorology validates ZARC fit and reads off grounded crops/municipalities.
6. Author and populate the validation matrix (`03` §6) from the registered sources (ZARC first), growing it as sources are registered.

## 7. Sources

- Internal: `01-mvp-definition-and-scope.md`; `02-mvp-prd.md`; `03-ai-agent-spec-and-validation-matrix.md`; `04-architecture-and-nfr-requirements.md`; `00-discovery/01-domain-experts.md` (domain prioritization); `01-foundation/03–05`.
- External: ZARC/MAPA and Embrapa pages linked inline in §5 (public-domain official sources; rephrased for licensing compliance; re-verify figures before building the coverage package). No agronomic conclusions are asserted by the PM.
