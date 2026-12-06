# MVP seeds

> The starting notes for the MVP phase. The foundation (`product/01-foundation/`) describes the ideal, full product and deliberately contains no MVP material; everything about scope, first market, and sequencing lives here instead.
> Nothing on this page is decided. It exists so the MVP phase begins from what has already surfaced rather than from a blank page. The MVP phase owns all of it — it will validate, cut, and decide.

## How to use this file

- Read the foundation first (`product/01-foundation/`, files 00–05) for *what* and *why*.
- Use this file as the holding place for MVP-shaping decisions, ideas, and open questions.
- The richest raw sources to carry forward are `product/00-discovery/00-product-vision-draft.md` §10 (conceptual MVP scope) and §11 (open points), and `product/00-discovery/01-domain-experts.md` ("Suggested prioritization for the MVP").

## A. MVP-scoping decisions still open

Surfaced in discovery (`00-product-vision-draft.md` §11). These shape the first build and belong to the MVP phase.

| # | Decision | Why it matters for the MVP | Needs |
|---|----------|----------------------------|-------|
| M1 | Initial crop, region, growing environment, and system | Defines the first end-to-end slice and which Conditional domains (foundation `03`) activate first | Operator + agronomy / olericulture / agrometeorology |
| M2 | Primary channel: web, mobile, WhatsApp, or a combination | Shapes the journey, the offline strategy, and feasibility | Operator + engineering |
| M3 | Strategy for limited connectivity | Affects what the MVP can promise in the field | Operator + engineering |
| M4 | Timeline, weekly availability, and stack / technology constraints | Gates how much fits the first build | Operator + engineering |

## B. MVP ideas already surfaced (from discovery §10)

Captured as-is, not decided. Source: `00-product-vision-draft.md` §10.

- Prove **one complete, reliable journey**, not breadth.
- A first country; one region, one environment, one system; a small, explicit crop set (candidates and rationale from the agronomy domains).
- Explainable feasibility; data collection when coverage requires it (record period and quality).
- A management plan as structured output; tasks and inspections.
- Climate via an adapter, with real or simulated data (ZARC/MAPA a candidate source for Brazil).
- Sensor recommendation and MQTT telemetry simulation.
- Image-based triage, limited scope, with human referral.
- Records of production, costs, and surplus.
- Systematic evaluation of AI responses and tool calls.
- Resilience module limited to instructions, guides, and checklists.

## C. Leanings to re-confirm

From discovery; treat as leanings, not locked.

- "Brazil as the initial launch" (discovery §11, Decided) — re-confirm as the MVP's first coverage package.
- The marketplace is a foundation-level pillar but a later horizon (foundation `04`); it is **not** part of the MVP's first journey.

## D. MVP out-of-scope (from discovery §10)

Carry forward as the MVP's explicit "not now": marketplace / payments; coverage of any crop in any place; all environments and systems at once; dynamic resilience operation during outages; automatic pesticide prescription; autonomous equipment operation; international regulatory coverage.

## E. First domain set for the MVP

A starting point for which experts and sources the MVP needs first; source: `01-domain-experts.md`, "Suggested prioritization for the MVP". Critical from the outset: the core agronomic decision (agronomy, olericulture, physiology, soil, nutrition/inputs); climate and space (agrometeorology/ZARC, GIS); limited plant health (pathology, IPM); instrumentation; knowledge and compliance (source curation, regulatory/LGPD); people and content (rural extension); economics; resilience (instructional only). The environment/system-conditional experts depend on **M1**.

## Sources

- Internal: `product/00-discovery/00-product-vision-draft.md` §10–11; `product/00-discovery/01-domain-experts.md` ("Suggested prioritization for the MVP").
