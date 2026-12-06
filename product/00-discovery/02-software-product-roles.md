# Software and product roles

> Document derived from `00-product-vision-draft.md` and `01-domain-experts.md`. It covers the **software and product** dimension: who **defines** the MVP and who **builds** it. The MVP's core is agentic AI systems, with a target delivery of Oct 2027.

## Purpose of this document

Name the software and product roles required for the MVP, indicate where each one contributes to the draft, and separate what is **critical**, **minimum baseline**, and **deferrable**. This is not an implementation plan or a hiring list.

## How it fits together

- The **long-term vision** (phase 1) comes first and is broader.
- The **definition** roles (Block A) then produce the **MVP definition document**—scope, journeys, validation matrix, and technical boundaries.
- The **construction** roles (Blocks B and C) implement that document.
- All of them **consume** rules, data, and verifiable sources from the domain experts (`01`); they do not replace that foundation.

## Capacity context (real constraint)

~10 h/week, solo execution, Dec 2026 → Oct 2027 (~430 total hours). This **cannot accommodate** one role per person. In practice, you will wear several hats; the value of this list is to identify **which hats are unavoidable for the MVP**, which should remain minimal, and which to defer. The final section translates the ideal roster into a realistic form.

## Principles guiding all roles

- The LLM is an **interface and orchestration layer**, not the source of truth (see `00`, section 4).
- Every recommendation is **traceable** to a source, rule, and version (sections 4, 7, and 8).
- Calculations, validations, thresholds, and **alerts are deterministic**, outside the LLM's free judgment.
- The MVP scope proves **flow depth**, not coverage breadth.

---

# Block A — Roles that define the MVP

### 1. Technical AI Product Manager (AI Product Manager)

- **Why:** this role **shapes and defines the MVP**. Without scope, acceptance criteria, and metrics, construction cannot begin and there is no way to prove value by Oct 2027.
- **Contributes to:** sections 1 and 2 (value and audience); 3.1–3.6 (complete journey—including monitoring, alerts, and cycle closing); 10 (MVP scope); 11 (closing open points: environment, system, and pilot crop).
- **Deliverables:** MVP definition document (scope, **non-goals**, acceptance criteria); journey map; **validation matrix** (3 environments × 3 evidence conditions); product and agent-quality metrics (accuracy, source citation, **correct refusal rate**); prioritized backlog for actual capacity.

### 2. Software and solutions architect (specialization in agentic systems)

- **Why:** this is the product's **software architect**—answering “yes” to your question, with a focus on agents, because the differentiator lies in the structure of the agents and the verifiability of their results.
- **Contributes to:** section 4 (LLM × deterministic boundary); 6 (adapters and mocks); 7 (enterprise and scale concerns); 8 (core entities); 10 (technical feasibility of the scope).
- **Deliverables:** agentic architecture (agents, tools, orchestration, memory); **LLM × deterministic boundary**; traceable tools/data/rules layer; verification, observability, and evaluation layer; data contracts and replaceable adapters (dev×real); decoupled sensor ingestion, asynchronous processing, and simple multi-tenancy.

---

# Block B — Product and design

### 3. Product Designer (UX/UI) focused on conversational AI and accessibility

- **Why:** the audience is family farmers, without assuming technical knowledge. The interface must guide the conversation, **explain technical results accessibly**, and show sources, uncertainties, and verdicts (“feasible with restrictions,” “not recommended”) without inducing false confidence. In an AI product, UX is what makes verifiability perceptible to the user.
- **Contributes to:** section 2 (beginners and experienced users); 3.1–3.6 (the entire journey and its presentation); 4 (accessible language, adaptation to the user's level); 11 (open point: channel). Interfaces with the rural extension/instructional design expert (`01`, No. 21).
- **Deliverables:** interface flows for the journey; display patterns for sources, uncertainty, and refusal; content design (UX writing) in accessible language; accessibility and mobile-first definition; prototypes testable with the audience. _(In the MVP, user research and UX writing remain within this role.)_

---

# Block C — Construction engineering

### 4. AI / agents engineer

- **Why:** builds the core—agent orchestration, tool use, RAG over curated sources, structured outputs, and multimodal image-based triage. This is where the differentiator lives.
- **Contributes to:** section 4 (what the LLM does: onboarding, querying tools/bases, explaining, generating structured plans, multimodal triage); subsection “Scientific guidance for multiple growing environments and systems” (applied RAG); 3.5 (image-based triage).
- **Deliverables:** implementation of agents and the tool flow; RAG pipeline over the curated base (`01`, No. 24); structured-output contracts; integration of a classical vision model when it is better than the LLM; versioned prompts.

### 5. LLMOps and evaluation engineer

- **Why:** the central outcome of the work is to **systematically evaluate agent responses and tool calls**; this requires an evaluation framework, versioning, AI observability, and cost control.
- **Contributes to:** section 7 (versioning of prompts/tools/knowledge/evaluations; AI cost; observability); 10 (systematic evaluation); 3×3 matrix.
- **Deliverables:** evaluation framework (matrix cases; accuracy, citation, and correct-refusal metrics); behavioral regression tests; observability and cost dashboards; versioning and release of prompts/tools/knowledge.

### 6. Back-end engineer

- **Why:** houses the **deterministic truth**—feasibility rules, area/cost/calendar calculations, thresholds, and alert generation—as well as tenancy, auditing, APIs, and asynchronous/idempotent processing.
- **Contributes to:** section 4 (what remains outside the LLM); 7 (tenancy, auditing, asynchronous processing, idempotency); 8 (entities and persistence).
- **Deliverables:** deterministic rules and calculation engine; **deterministic alert generation**; APIs and data model; tenancy, roles, and audit trail; idempotent asynchronous events.

### 7. Data engineer

- **Why:** the product depends on official sources with provenance, coverage packages by country/region, and controlled mocks; someone must build the adapters, pipelines, and fixtures with provenance, including ingestion of the knowledge base that feeds RAG.
- **Contributes to:** section 5 (coverage package; adapters for official APIs/files); 6 (contracts based on real sources; fixtures/snapshots with provenance; marked mocks); 8 (Source, Evidence, Coverage).
- **Deliverables:** source adapters (e.g., ZARC/climate) replaceable between dev and real; knowledge-base ingestion pipeline for RAG; fixtures/snapshots with provenance and synthetic-data marking; coverage-package model.

### 8. IoT / telemetry engineer

- **Why:** the MVP recommends sensors and **simulates MQTT telemetry**, with decoupled ingestion; the telemetry contract and simulation must be designed. Real hardware and firmware are future evolutions.
- **Contributes to:** 3.4 (sensors and readings in monitoring); 8 (Sensor and Reading); 10 (sensor recommendation and MQTT telemetry simulation); 7 (decoupled ingestion). Interfaces with the instrumentation expert (`01`, No. 15).
- **Deliverables:** telemetry contract and MQTT topics; sensor/telemetry simulator; ingestion decoupled from the application. _(Device provisioning and firmware are left for the long-term vision.)_

### 9. Front-end / application engineer

- **Why:** materializes the journey in the chosen channel. The channel is an **open point** (web, mobile, WhatsApp, or a combination), and the choice defines the front-end stack.
- **Contributes to:** 3.1–3.6 (the journey in the channel); 11 (open point: main channel). Works with the Designer (3).
- **Deliverables:** application for the chosen channel; integration with APIs and the agent flow; display of sources, uncertainty, and verdicts according to the design.

### 10. DevOps / platform / cloud engineer

- **Why:** the vision treats scale as an **architectural goal** and requires observability, cost control, and reproducible environments; even the MVP needs CI/CD, infrastructure, and managed secrets.
- **Contributes to:** section 7 (observability, cost, capacity planning as a goal—not proven in the MVP); 6 (dev×real environments).
- **Deliverables:** CI/CD and infrastructure as code; environments and secrets management; observability and cost stack; basis for capacity planning, without claiming proven scale.

### 11. Security and privacy engineer (AppSec + AI)

- **Why:** the system stores user data (LGPD), isolates tenants, and ingests external content and images—a surface for leakage and for typical AI attacks (prompt injection, untrusted content treated as instructions).
- **Contributes to:** section 7 (tenant isolation, auditing); 4 (limits on what the LLM can do); personal data (LGPD). Interfaces with legal-regulatory expertise (`01`, No. 26).
- **Deliverables:** authorization and isolation model; applied LGPD requirements; AI defenses (prompt injection, treatment of untrusted content as data); secrets management together with DevOps.

### 12. Quality / test engineer

- **Why:** beyond conventional software testing, there is the challenge of validating **non-deterministic** agent behavior and cases by coverage context.
- **Contributes to:** section 5 (test cases specific to the context); 10 (reliable journey). Overlaps with LLMOps/evaluation (5).
- **Deliverables:** test strategy and automation; cases by environment/scenario in the matrix; behavioral regression testing integrated into the evaluation framework.

---

# Prioritization for the MVP (what is actually necessary)

**Critical—the MVP does not exist without them:** 1 (PM), 2 (architect), 4 (AI/agents), 5 (LLMOps/evaluation), 6 (deterministic back-end), 7 (data/sources). Plus enough of 3 (UX) and 9 (front-end) for a usable journey.

**Minimum baseline—present, but at the minimum level:** 8 (IoT only as a contract + MQTT simulation), 10 (lean DevOps on managed services), 11 (basic security: tenancy, authz, secrets, awareness of prompt injection and LGPD), 12 (quality folded into the No. 5 evaluation framework).

**Deferrable / long-term vision:** IoT with real hardware and firmware; a dedicated security role; dedicated QA; DevOps for scale to millions (scale is an architectural goal, not proven in the MVP—`00`, section 7).

---

# Realistic form for 10 h/week, solo

With ~430 total hours, the roster above becomes **a few hats** and substantial leverage from ready-made tools:

- **You accumulate:** PM (1) + architect (2) + essential UX (3) + AI/agents engineer (4) + a **full-stack** profile combining back-end (6), data (7), and front-end (9) + minimum evaluation (5) + lean DevOps (10).
- **“Full-stack” is the answer to your question:** at 10 h/week, it makes no sense to separate back-end, front-end, and data into distinct people; it is a single full-stack hat, provided the architecture (2) keeps the boundaries clean.
- **Levers that make this viable:** an agent framework to shrink No. 4; managed cloud to shrink No. 10; simulation for No. 8; the evaluation framework (5) absorbing QA (12).
- **What not to outsource to a “hat”:** the **LLM × deterministic boundary** (2/6) and the **evaluation framework** (5)—they are the core of what the work needs to prove and must not be cut.

> Planning consequence: build **one complete vertical slice in one environment** before replicating it across the three. Trying all three environments in parallel at 10 h/week is the most likely path to reaching Oct 2027 with everything half-finished.
