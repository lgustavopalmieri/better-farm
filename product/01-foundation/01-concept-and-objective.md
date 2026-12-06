# Concept and objective

## The problem it starts from

Someone with a plot, a balcony, a greenhouse, or a few containers wants to produce food — to eat, to sell, or both — and runs straight into questions they have no reliable way to answer. What can I grow here, given my climate, water, soil, space, and budget? When, and how? What will it cost, and will it pay off? Something looks wrong on this leaf — does it matter? And once there is a harvest, what happens to the surplus?

Good agronomic advice exists, but it is scattered, usually out of reach for someone without training or money, and rarely fitted to one person's exact conditions. General search and ordinary chatbots rush in to fill the gap with confident, unsourced answers that can be wrong in ways that cost a whole season. Better-farm exists to close that gap without adding to the noise.

## The core idea

Better-farm is a **production copilot**. Two words, both load-bearing. _Production_, because it is about growing real food in the physical world, not about information for its own sake. _Copilot_, because it conducts a whole journey alongside a person who stays in control, rather than answering one disconnected question at a time.

The journey has a natural arc:

1. **Decide** — work out what is feasible here, and choose.
2. **Plan** — turn the choice into steps, a calendar, tasks, and a cost estimate.
3. **Grow and monitor** — follow the plan, watch climate and conditions, and catch trouble early.
4. **Close the cycle** — record harvest, losses, costs, and surplus, and learn from them.
5. **Sell or trade** — turn surplus into income or exchange.

That final step carries as much weight as the first. Growing enough to eat makes a person fed; being able to sell or trade what they grow is what makes them **self-sustaining**. Better-farm holds both halves inside one line of product thinking. The selling half is realized through a companion marketplace; it is built after the growing half, but it is a pillar of the product and a real part of a producer's health, not an afterthought.

## What the product is made of

Each capability is a grounded tool or process, not free-form chat. Together they turn the arc above into something concrete.

- **Feasibility assessment.** Given a person's conditions and goal, the product says whether a crop is _feasible_, _feasible with restrictions_, or _not recommended_ — and, just as important, why: what it assumed, what data was missing, and which sources it leaned on. It never dresses a verdict up as a promise of yield.
- **Planning.** A chosen option becomes a structured plan — steps, calendar, tasks, inspections, the resources needed, and a cost estimate — that the person can actually act on.
- **Guided data collection.** When the evidence for a recommendation is not there yet, the product asks for a period of measurement (light, climate, water — whatever the decision needs), explaining what to collect, why, how often, and with what limits, and records how good the data turned out to be. Measuring first beats advising on air.
- **Monitoring.** Routines follow climate and whatever data is available — optionally from low-cost sensors, with manual notes as a fallback — so problems arrive as alerts and inspections instead of surprises.
- **Image-based triage.** For a suspected pest or disease, the person sends photos and a description; the product offers hypotheses, states its limits, asks follow-up questions, and refers to a human. It does not turn a photo into a definitive diagnosis or a prescription.
- **Closing the cycle.** Harvest, losses, costs, and surplus are recorded, building a memory the producer compares across cycles and the product learns from.
- **Selling and trading.** Surplus becomes income or exchange through the companion marketplace, so production supports the producer and not only their table.
- **Guidance across growing environments.** From pots and small spaces through greenhouses, hydroponics, underground cultivation, and artificial-light systems, the product gives guidance suited to each environment — with coverage added deliberately and openly, never assumed.
- **Food-resilience instructions.** For extreme scenarios, prepared guides and checklists, honest about what software can and cannot do when power or connectivity is gone.

## The decision that defines the architecture

One choice shapes all the others: the language model is the **interface, orchestrator, and explainer** — never the source of agronomic truth.

A language model is excellent at holding a conversation, noticing what is missing, calling the right tool, relating a plan to a person's real situation, and explaining a technical result in plain words. It is a poor place to _store_ agronomic fact, run exact arithmetic, or make regulated calls. So those responsibilities live outside its judgment, in code, rules, and curated knowledge that it consults but cannot overrule:

- feasibility rules, and which version of them applied;
- calculations of area, cost, units, and calendars;
- data validation and the stated limits of each source;
- tenancy, permissions, and auditing;
- sensor ingestion and storage;
- threshold checks and the alerts they raise;
- regulatory restrictions.

```mermaid
flowchart LR
    U[Person] <--> L[Language model\ninterface · orchestration · explanation]
    L --> T[Tools, rules, calculations,\ncrop memory]
    L --> K[Curated knowledge / RAG]
    T --> S[(Official & scientific sources)]
    K --> S
    L -.->|no validated basis| A[Says so:\n'I don't yet have a validated\nbasis for this']
```

Where a plain computer-vision, statistical, or machine-learning model does a job better than a language model, that model is used, and the language model keeps the conversation and the explanation. The aim is to use generative AI where it is genuinely the right instrument, and nowhere else.

## What better-farm is not

- Not a "generic agricultural chatbot" answering from the model's own memory.
- Not an authority that settles agronomy by opinion.
- Not a machine that issues diagnoses, yield guarantees, or pesticide prescriptions on its own.
- Not a product that claims to cover any crop in any place; where there is no validated basis, it says so plainly.

Note what is absent from this list: the marketplace. Selling and trading are part of what better-farm is _for_, not something it refuses to be.

## What a good outcome looks like

The objective, in one sentence:

> Turn a person's conditions, goals, and resources into a growing decision and a plan they can act on — and, as the product matures, into a way to sell or trade what they produce — with the risks, limits, and sources always in view.

This is the product's definition of done: the system has worked when a real person completes that arc. It becomes measurable feature by feature, not here; what the foundation fixes is _what_ is worth measuring:

- whether feasibility verdicts are **right** on the cases the product claims to cover;
- whether recommendations **cite** a real, checkable source;
- whether the product **declines** when it has no basis, rather than guessing;
- whether a real person gets **all the way through** the journey.

The third point is easy to misread, so it is worth being blunt: a correct refusal is a success. A product that names the edge of its knowledge is more useful, and far safer, than one that always has an answer.

## Who it is for

Better-farm is built for small-scale and family farmers, and for people beginning to produce for their own consumption, for local sale, or for both. It assumes no technical training and no expensive equipment, and it must carry a nervous beginner and an experienced grower through the same journey. The product is built for them, and not for large farms or agribusiness.
