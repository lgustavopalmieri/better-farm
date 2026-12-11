# ai-dev-kit — the AI-assisted development kit for better-farm

This folder is the project's **AI-assisted development kit**: the **tool-agnostic source of truth** for every artifact that drives the AI tools which _build_ **better-farm** — the **agents**, and (soon) the **skills** and **hooks**. If `apps/`, `architecture/`, and `product/` are the product, this folder is the harness that **builds** it.

**Keep one distinction sharp:** this kit is about the **AI that helps develop the application**, not the AI inside the product. better-farm's core business is AI/LLM-driven, but _that_ lives in `apps/` behind the product's own ports. Nothing here ships to users; it only configures the assistants that write, review, and automate the codebase.

The artifact you edit lives here; the **tool-specific files are generated** from it (e.g. a Kiro agent under `.kiro/agents/`), never hand-written. Edit the spec here, then regenerate.

## 1. What lives here

Each capability of the harness is its own **area** (a subfolder), and each area carries its own `AGENTS.md` with the detailed authoring and extraction rules for that capability:

- **`team-agents/`** — agent specifications (the specialists that build better-farm). **Authoritative guide: `team-agents/AGENTS.md`.**
- **`skills/`** — _(coming)_ tool-agnostic skill specifications (reusable procedures an agent can load on demand).
- **`hooks/`** — _(coming)_ tool-agnostic hook specifications (automations bound to events such as a saved file or a sent message).

Add a new area as a sibling subfolder with its own `AGENTS.md`; do not scatter kit artifacts outside `ai-dev-kit/`.

## 2. The one property: tool-agnostic, not project-agnostic

This holds for **every** area here (agents, skills, hooks):

- **Tool-agnostic** — a spec carries **no** Kiro/Codex/Qoder/Claude-Code-specific syntax, so the **same artifact can be implemented identically** across tools. This property must always hold.
- **Project-specific to better-farm** — a spec is expected to bake in the product's **enduring foundation** (vision, principles, non-goals, the domain map, the horizons, the defining LLM decision) so the artifact is a **specialist in our product**, not a generic one. Keep only genuinely **volatile** state (live build window, weekly capacity, still-open gate decisions, the current set of registered sources) **out** of the spec — the artifact reads it on demand from the product docs — so specs do not churn as those move.

## 3. Extraction: generating a tool-specific artifact from a spec

Do not hand-write tool-specific files; **generate them from the spec here.**

1. **Consult the target tool's official documentation first** to learn its exact format (file type, field names, structure). These vary by tool and change over time — verify, do not assume.
2. Generate the tool-native file from the spec, preserving the spec body verbatim and adding only the tool's required wrapper (e.g. frontmatter).
3. **Regenerate whenever the spec changes.** The spec, not the generated file, is the thing you edit.

Where generated files land is the tool's convention, not this folder — e.g. Kiro agents in `.kiro/agents/*.md`. Keep the generated file in sync with its spec here.

Typical prompt: _"Consult `<tool>`'s official documentation for its `<agent|skill|hook>` format, then generate a `<tool>` file from `<area>/<spec>.md`."_

## 4. Conventions (shared across areas)

- One artifact per file; filename = the artifact's role in **kebab-case**.
- **English.**
- Each area owns its detailed rules in its own `AGENTS.md` (anatomy, skeleton, index). This file governs the folder as a whole; defer to the area guide for specifics.
- **Separation of concerns** carries over from the product team: product artifacts own the "what / why", engineering artifacts own the "how", and domain truth comes from domain-expert artifacts and official sources — never invented.

## 5. Index of areas

- `team-agents/` — agent specs. Current agents: AI Product Manager, Software & Solutions Architect, Backend Engineer, Frontend Engineer. See `team-agents/AGENTS.md`.
- `skills/` — _(coming)_
- `hooks/` — _(coming)_

_(Add new areas here.)_
