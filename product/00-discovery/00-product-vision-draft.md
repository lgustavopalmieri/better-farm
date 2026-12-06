# Product vision

> Living synthesis of the decisions and ideas raised so far. This document describes the product vision and does not yet constitute an implementation plan.

## Origin and purpose

This idea stems from the need to put the knowledge from my MBA in Software Engineering with AI into practice. The goal is to explore **AI-native** application development as fully as possible, using artificial intelligence, RAG, agents, and other techniques in a scalable, useful way connected to real problems—not as isolated demonstrations, but as capabilities that generate verifiable value.

This vision also includes professional, scientifically grounded guidance for crops in greenhouses, enclosed environments, hydroponic systems, underground cultivation, environments with artificial light, pots, and other systems. When evidence is lacking, the platform may request periods of data collection on light, climate, water, and other variables before preparing recommendations, rather than improvising answers.

> **Knowledge, food, and action in the physical world**
>
> This application is intended to be a bridge between ancestral knowledge and scientific knowledge, bringing these bodies of knowledge together and making them applicable to contribute to food security for human beings and, when necessary, animals.
>
> It should also be a bridge to humanoids, machines, and robots: systems capable of querying context, understanding plans and tasks, and physically operating this ecosystem through appropriate interfaces and protocols, with safety, authorization, supervision, and auditing.
>
> This is a long-term vision. It guides the architecture but does not expand the current MVP scope.

> **Food resilience and extreme scenarios**
>
> The long-term vision also includes progressively preparing the platform for extreme infrastructure-disruption scenarios—SHTF—and survivalism practices, focusing on food security, minimum continuity of production, and preservation of life.
>
> In the MVP, this module will be exclusively instructional, with instructions, guides, and checklists. It will not promise dynamic recommendations, monitoring, automation, or LLM availability when power, connectivity, or infrastructure is unavailable.

## 1. Core idea

A **production copilot for small-scale farmers and family farmers**, helping from the initial decision—“what can I produce here, with my resources and for my goal?”—through crop monitoring.

The platform combines:

- Feasibility assessment.
- Crop planning.
- Contextualized, explainable guidance.
- Scientific guidance for different growing environments and systems.
- Guided data collection before planning, when necessary.
- Tasks, inspections, and alerts.
- Climate data and low-cost sensors.
- Image-based problem triage.
- Records of production, costs, and surplus.
- Food-resilience instructions for extreme scenarios.

In the expanded product vision, the copilot should support everything from small pots and limited spaces to greenhouses, enclosed environments, hydroponics, underground cultivation, and systems with artificial light. This breadth will be built progressively, with explicit coverage and scientific grounding, without assuming that all environments will be available in the MVP.

Preparation for SHTF scenarios is also part of the product vision, but its initial presence will be limited to the instructional module. Resilient operation, degraded modes, and continuity under extreme conditions remain future evolutions.

The differentiator is not simply “chatting with an LLM about agriculture,” but conducting a complete journey with **tools, data, rules, crop memory, and recommendation traceability**.

## 2. Audience and value proposition

The initial product's exclusive audience will be:

- Small-scale farmers.
- Family farmers.
- People who want to start production for their own consumption, local sales, or both.

The platform must serve both beginners and producers with some experience, without assuming technical knowledge or access to expensive equipment.

The main value outcome is:

> **Turn a person's conditions, goals, and resources into an understandable growing decision and an executable plan, making the risks, limitations, and sources used clear.**

Large farms, cooperatives as an enterprise hierarchy, and complex harvest operations are not part of the initial focus.

## 3. Main envisioned journey

### 3.1 Registration and context

- The user creates an account and a production unit.
- They provide location, area, goal, experience, budget, water availability, time, and infrastructure.
- They may provide soil characteristics or state that they do not yet know them.

### 3.2 Feasibility assessment

- The system assesses only covered crops and regions.
- It presents results as **feasible**, **feasible with restrictions**, or **not recommended**.
- It explains the reasons, missing data, assumptions, and sources.
- It does not present the answer as a guarantee of yield or harvest.

### 3.3 Selection and planning

- The user chooses an alternative.
- When necessary, the copilot requests prior collection of light, climate, water, or other variable data before generating the plan.
- The copilot generates a plan with steps, a calendar, tasks, inspections, resource requirements, and a cost estimate.
- The plan can be revised when conditions change.

### 3.4 Monitoring

- Routines query climate and available data.
- Sensors may be suggested but are not required.
- Readings and reports feed alerts and inspection recommendations.
- Manual records remain a low-cost alternative.

### 3.5 Image-based triage

- The user submits photos and describes the symptoms.
- The system presents hypotheses, limitations, and follow-up questions.
- It may request new images and recommend a technical assessment.
- It does not automatically turn a photo into a definitive diagnosis or pesticide prescription.

### 3.6 Closing the cycle

- Records of harvest, losses, costs, and surplus.
- History for the producer's learning and comparison between cycles.
- No marketplace, payments, or commercial intermediation in the MVP.

## 4. Where the LLM fits—and where it should not

The LLM is especially useful for:

- Conducting conversational onboarding.
- Identifying missing information.
- Querying tools and knowledge bases.
- Explaining technical results in accessible language.
- Generating plans and tasks in a structured format.
- Relating reports, climate, sensors, and crop history.
- Supporting multimodal image-based triage.
- Adapting communication to the user's knowledge level.

It **must not be the primary source of agronomic truth**.

The following must remain outside the LLM's free judgment:

- Feasibility rules and their versions.
- Calculations of area, costs, units, and calendars.
- Data validation and source limits.
- Tenancy control, permissions, and auditing.
- Sensor ingestion and storage.
- Threshold evaluation and deterministic alert generation.
- Regulatory restrictions.

If a classical computer vision, statistics, or ML model proves better for a specific task, it may be used. The LLM will remain responsible for interaction, orchestration, and explanation. This avoids using generative AI where it is not the appropriate tool.

### Scientific guidance for multiple growing environments and systems

The LLM must be able to guide the user in an always professional, technical, and scientifically grounded manner, supporting instruction, planning, management, and monitoring of crops in different contexts, including:

- Greenhouses and enclosed environments.
- Hydroponic systems.
- Underground cultivation.
- Environments with artificial light.
- Pots, small containers, and limited spaces.
- Other systems formally covered in the future.

This range will require robust RAG, curation, and mapping of sources, scientific studies, and technical data, as well as a sensor strategy compatible with each environment. Light, climate, water, and other relevant variables may need to be measured before any recommendation.

The LLM may request data collection for a few days—or for the technically necessary period—before preparing the plan. It must explain what to collect, why, at what frequency, and what limitations exist. The resulting plan must record the observed period, data quality, gaps, and uncertainties.

When there is insufficient evidence or coverage, the correct course of action will be to request more data, reduce the scope of the recommendation, or state the limitation, never filling the gap with generic knowledge presented as scientific.

This breadth is a product direction. Coverage will be progressive and explicit, not a promise that all these systems will be in the MVP.

## 5. Brazil first, but prepared for the world

The wording that guides the product is:

> **Global architecture from the start; official, validated coverage only in the countries, regions, and crops effectively supported.**

Therefore, “launching in Brazil” does not mean spreading Brazilian rules throughout the code. And “being global” does not mean letting the LLM answer about any country based only on its internal knowledge.

Each supported country would need a **local coverage package**, conceptually composed of:

- Country, region, and administrative divisions.
- Language, currency, units, time zone, and calendar.
- Registry of authorized official and scientific sources.
- Adapters for official APIs or files.
- Covered crops, cultivars, and cycles.
- Regionalized agronomic rules and management windows.
- Applicable regulatory restrictions.
- Data provenance, license, version, and update date.
- Test and evaluation cases specific to that context.
- Limitations and situations requiring local human review.

In Brazil, ZARC/MAPA has already proven to be a promising source for climate-related planting risk, with data by municipality, crop, cycle, soil, and ten-day periods. This has been verified. The other sources and the agricultural scope have not yet been finalized.

In Norway, the same journey could exist, but with **Norwegian local sources, rules, climate, crops, language, and requirements**. None of these sources has been researched yet, and it must not be assumed that simply replacing endpoints is enough. Expansion would require local validation; gathering official laws and articles does not by itself guarantee compliance or agronomic correctness.

If there is no coverage for a combination of country, region, and crop, the correct behavior will be to say:

> **“I do not yet have a validated basis for recommending this crop in this location.”**

## 6. Real data as reference, mocks in development

Development may use mocked data, but it must not be freely invented.

The principle will be:

- Model contracts from real sources.
- Create fixtures and snapshots with identified provenance.
- Simulate sensors, climate, and external responses when necessary.
- Clearly mark synthetic or outdated data.
- Never present a mock as if it were a current climate condition or official recommendation.
- Keep adapters interchangeable between the development environment and real integrations.

## 7. Enterprise and scale concerns

Even when simplified, the product must preserve:

- Isolation between tenants.
- Simple roles, such as owner, family member, and technical collaborator.
- Auditing of recommendations, sources, rules, and versions used.
- Asynchronous processing for integrations and routines.
- Sensor ingestion decoupled from the main application.
- Observability, error tracking, and AI cost control.
- Versioning of prompts, tools, knowledge, and evaluations.
- Idempotency in events and commands.

“Supporting millions of users” is an **architectural goal and a capacity-planning exercise**. The MVP must not claim that this scale has been proven without corresponding tests and infrastructure.

## 8. Core entities that have already emerged

Without finalizing the definitive data model, the main concepts are:

- User and Organization/Tenant.
- Production Unit and Growing Area.
- Environment and Growing System.
- Crop and Crop Cycle.
- Producer Profile and Goal.
- Data Collection and Observation Window.
- Feasibility Assessment.
- Management Plan and Task.
- Inspection and Occurrence.
- Sensor and Reading.
- Alert and Recommendation.
- Source, Evidence, and Rule Version.
- Harvest, Cost, and Surplus.
- Coverage by Country/Region/Crop.

Animals may remain a future domain possibility, but they are not part of the current scope.

## 9. Resilience and extreme scenarios (SHTF)

The platform must be progressively prepared for extreme infrastructure-disruption scenarios—referred to here as **SHTF**—and survivalism practices, always focusing on food security, minimum continuity of production, judicious use of resources, and preservation of life.

> **In the MVP, this module will be exclusively instructional.**
>
> It may offer previously prepared instructions, guides, and checklists, but it will not promise dynamic recommendations, monitoring, sensors, automation, or LLM availability during a crisis.

In such scenarios, the lack of power, connectivity, and infrastructure may make parts of the platform—or all of it—unviable. This limitation must be explicit in the product and its content. Resilient operation, degraded modes, and continuity under extreme conditions will be explored in future phases.

As with the other modules, the instructions must have provenance, limits of application, and appropriate review, without turning generic content into a universal agronomic recommendation.

## 10. Conceptual MVP scope

The MVP must prove **one complete, reliable journey**, not global coverage:

- Brazil as the first country.
- One region, one environment, and one production system still to be chosen.
- A small, explicit set of supported crops.
- Modeling of the environment and growing system, even with restricted initial coverage.
- Explainable feasibility assessment.
- Prior data collection when required by coverage rules, recording the period and quality of observations.
- Management plan generated with structured outputs.
- Tasks and inspections.
- Climate via an adapter with real or simulated data.
- Sensor recommendation and MQTT telemetry simulation.
- Image-based triage with limited scope and human referral.
- Records of production, costs, and surplus.
- Systematic evaluation of AI responses and tool calls.
- Resilience/SHTF module limited to instructions, guides, and checklists, with no promises of operation during power or connectivity outages.

Out of scope:

- Marketplace.
- Payments.
- Coverage of any crop in any location.
- Coverage of all growing environments and systems.
- Dynamic operation of the resilience module during power or connectivity outages.
- Automatic prescription of crop-protection products.
- Autonomous operation of equipment.
- International regulatory coverage.

## 11. Consolidated decisions and open points

### Decided

- Small-scale farmers and family farming as the exclusive focus.
- Product as a decision and monitoring copilot.
- Emphasis on applied AI engineering within an end-to-end journey.
- Professional, scientifically grounded guidance for multiple growing environments and systems, with progressive coverage.
- Prior data collection as a possible step before preparing a plan.
- Resilience/SHTF module in the MVP only as instructions, guides, and checklists.
- Brazil as the initial launch.
- Architecture prepared for international expansion.
- Simplified multi-tenancy.
- Official and scientific sources as the knowledge base.
- Controlled mocks in development.
- No marketplace in the MVP.

### Open

- Initial crop, region, environment, and growing system for the MVP.
- Timeline and weekly availability.
- Stack and technological constraints of the MBA.
- Main channel: web application, mobile experience, WhatsApp, or a future combination.
- Strategy for limited connectivity.
- Future strategy for resilient operation and degraded modes for crisis scenarios.
- Whether Norway will be only an architecture study or a real expansion desired later.

## Final synthesis

The most important decision consolidated by this vision is:

> **We are not building a “generic agricultural ChatGPT”; we are building a decision and execution system in which the LLM is an intelligent interface over verifiable data, rules, and tools.**
