# ADR-0007 — AI stack: LangGraph + LangSmith + Ragas, LLM behind a port to Bedrock

- **Status:** Accepted
- **Date:** 2025-12
- **Relates to:** ADR-0002 (why the AI contexts are Python); `NFR-7` (tracing), `NFR-9` (AI cost), `NFR-10` (versioning), `NFR-11`/`FR-14` (eval gate); `03` agent spec

## Context

The agent is a controller with a coverage gate (guard clause), tool routing, abstention branches, and an async plan-generation path. The product's one rule forbids ungrounded claims and requires every prompt/tool/knowledge item to be versioned and recorded on the output. Framework churn and hidden, unversioned prompts are a direct risk to that rule. The richest agent/RAG/eval tooling is in Python, which is why the AI contexts are Python (ADR-0002).

## Decision

- **LangGraph** for agent orchestration — its explicit graph/state-machine model fits the gate → route → abstain flow and gives inspectable, checkpointable runs (useful for async plan generation and tracing).
- **LangChain only selectively** — document loaders, splitters, retriever interfaces where it saves real time. **Tool contracts and prompts are our own versioned artifacts**, not buried in the framework. Versions pinned.
- **LLM behind a port → Amazon Bedrock** (Claude). The port lets us swap models and evaluate across models; **AI-cost accounting wraps the port** (`NFR-9`).
- **LangSmith** for observability of the agent: turns, tool calls, token cost per journey, prompt versions. Chosen over Langfuse to avoid self-hosting a second system; it is the native fit for LangGraph. OpenTelemetry covers the non-agent traces (and spans Python↔Go).
- **Ragas** for RAG grounding/faithfulness metrics (`03` §7; VM-07, VM-10).
- **The CI release gate is explicit code.** LangSmith/Ragas provide datasets and metrics; a thin **pytest (or promptfoo) harness** runs the validation matrix (`03` §6) in GitHub Actions, asserts thresholds against recorded baselines, and **fails the build on regression** (`FR-14`, `NFR-11`). Eval metrics alone are not a gate until an assertion fails the build.

## Consequences

**Positive**
- Orchestration, tracing, cost, and eval are covered by tools that fit the requirements closely.
- Prompts/tools/rules live as versioned artifacts of ours, satisfying `NFR-10` and keeping the one rule enforceable.
- The LLM port keeps model choice and provider open and makes cross-model evaluation possible.

**Negative / cost**
- The Lang* ecosystem churns; pinned versions and keeping contracts/prompts in our own code (not the framework) are the mitigations.
- LangSmith is a managed dependency; acceptable for a solo builder valuing velocity.

## How it stays swappable

The LLM is behind a port (Bedrock → any provider). Prompts and tool contracts are our artifacts, so replacing LangGraph/LangChain does not touch the domain. The eval harness is our code and framework-agnostic.
