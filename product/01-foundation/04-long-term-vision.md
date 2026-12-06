# Long-term vision

## Horizons, not a calendar

The vision is a direction, not a dated plan. It is expressed as **horizons** — stages of capability, each resting on the one before. Later horizons must be _possible_ without tearing up earlier ones, which is why they shape the architecture today even though they are built later. No dates are promised here; sequencing is deliberate, timing is not.

A word of caution against a common misreading: "later" is not "lesser." Some of the most important parts of better-farm — the marketplace above all — live in a later horizon. Their position in the sequence reflects dependency and effort, not importance.

```mermaid
flowchart LR
    H1["Horizon 1\nA trustworthy journey\n· decide → plan → grow → close\n· evidence-first, honest limits\n· resilience: instructional only"]
    H2["Horizon 2\nBreadth, and the living\n· more crops, environments, systems\n· the marketplace: selling & trading\n· more places covered"]
    H3["Horizon 3\nThe physical world & resilience\n· supervised machines / robots\n· resilient operation under crisis\n· eventually, animal food security"]
    H1 --> H2 --> H3
```

## Horizon 1 — A trustworthy journey

The base everything else rests on: one complete journey, done end to end and done honestly, before any breadth is added. A person decides what is feasible, gets a plan they can act on, collects data first when the evidence demands it, monitors with whatever is available (optionally low-cost sensors, with manual notes as a fallback), gets careful image triage that refers out rather than diagnosing, and closes the cycle with records that become memory. The resilience module, at this stage, is purely instructional. The whole point of this horizon is to prove that the product can be _trusted_ on a narrow slice before it is _broad_ on a wide one. Depth first, reach second.

## Horizon 2 — Breadth, and the living

Two expansions happen here, and they belong together because self-sustainability needs both.

**More of the growing world.** Coverage widens — explicitly and with evidence each time — to more crops, more environments and systems (greenhouses and other controlled environments, hydroponics and other soilless systems, artificial light, underground cultivation, containers and small spaces), deeper monitoring per environment, and more places, each added as its own validated coverage package. Breadth never outruns the evidence behind it.

**The marketplace — the selling half of the product.** This is where producing becomes a living. A producer who wants to sell or trade does so through a companion application, **`better-farm-marketplace`** — in practice a separate app, with _total data integration_ with better-farm. It is a large undertaking, which is why it sits in this horizon; it is also essential, because without it the product helps a person feed themselves but not sustain themselves.

Its value is a two-way loop between the marketplace and the platform's intelligence, not e-commerce for its own sake:

```mermaid
flowchart LR
    P[Producer decides to sell / trade] --> MKT[better-farm-marketplace\nseparate app · full data integration]
    MKT -->|real prices, what actually sells| INT[Platform intelligence\nfeasibility · cost/surplus · planning]
    REG[(Regional official data +\ngrowing proprietary data)] --> INT
    INT -->|what is worth producing here,\nand for whom| P
```

- **Producer → marketplace → intelligence.** When a producer sells, the marketplace captures real prices, real demand, and what actually moves locally; that flows back to sharpen feasibility, cost and surplus estimates, and planning — grounded in the market the producer truly faces rather than in assumptions.
- **Market data → decision.** The platform reads market data by region and product type to suggest not just _what can grow here_ but _what is worth growing here, and for whom_ — opening a path to income, to trade and barter between producers, and toward sustainable local food economies.

The market data itself starts from **regional official sources** — government and economic data for the producer's region or chosen selling market — and, as the marketplace is used, its own activity builds a proprietary dataset. Over time, and with enough of it, the platform becomes **self-sufficient in market data** and can read local demand on its own. The invariants below hold here too: market figures carry provenance and date, the product never guarantees profit, and informal barter and formal sale are kept distinct.

## Horizon 3 — The physical world and resilience

The farthest reach, where the product stops only advising and starts, carefully, acting.

- **Supervised physical operation** by machines, robots, and humanoids that can read context, understand plans and tasks, and act through appropriate interfaces — always under safety, authorization, supervision, and auditing, and never autonomous without a human.
- **Resilient operation and degraded modes** during infrastructure disruption: minimum continuity of production and preservation of life when power, connectivity, or even the language model may be gone.
- **Animal food security**, as an eventual future domain rather than a present commitment.

## What must stay true across every horizon

The product grows; these do not bend.

1. **Evidence over opinion** — the language model is the interface and orchestrator; verifiable data, rules, and tools are the source of truth.
2. **Traceability** — every material recommendation carries provenance, version, and date.
3. **Honest limits** — abstain, collect more data, or narrow the claim rather than improvise; never present a mock, or traditional knowledge, as current scientific fact.
4. **A human in charge of high-stakes acts** — diagnosis, pesticide decisions, and any physical operation keep a person in authority.
5. **Isolation, auditing, and privacy** — tenant isolation, auditing of sources, rules, and versions, and data protection hold at every scale.

## Honesty about scale and about crises

Two temptations are worth naming so the product resists them.

Scale is a goal, not a trophy. "Supporting millions of users" is an architectural target and a capacity-planning exercise; the product must never assert a scale it has not actually tested.

Crises have hard limits. When power, connectivity, and infrastructure are gone, parts of the product — or all of it — may simply not work. That limit is stated openly, in the product and in its content, and the resilience module promises no dynamic behavior it cannot deliver during an outage.
