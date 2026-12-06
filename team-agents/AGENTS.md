# team-agents — authoring & extraction guide

This folder holds **canonical, tool-agnostic agent specifications** — the source of truth for the AI agents that build this software. This `AGENTS.md` is the guide any contributor (human or AI) follows to **(a)** extract a spec into a specific tool's native format and **(b)** author a new agent here. It is intentionally **agent-agnostic**: it describes the pattern, not any single agent.

## 1. What lives here

- **One file per agent**, each a self-contained spec.
- Specs are **tool-agnostic** (no Kiro/Codex/Qoder-specific syntax) and **project-agnostic** (no hardcoded vision, timelines, or rosters — those are runtime inputs).
- The spec is what you edit; tool-specific agent files are **generated** from it, never hand-written.

## 2. Extracting a spec into a specific tool

Do not hand-write tool-specific agents; generate them from the spec.

**Before generating for any tool, consult that tool's official documentation** to learn its exact agent format. File type, field names, descriptions, and structure vary by tool — do not assume them, verify them. The file types below are indicative examples only and may change.

- **Kiro** — e.g. Markdown-based agents.
- **Codex** — e.g. TOML-based agents.
- **Qoder** — check its official documentation for the current format.
- **Claude Code or any other tool** — check its official documentation and generate that tool's native agent/config format.

Typical prompt: "Consult `<tool>`'s official documentation for its agent format, then generate a `<tool>` agent from `<spec-file>.md`."

Regenerate the tool-specific agent whenever the spec changes. The spec, not the generated file, is the thing you edit.

## 3. Anatomy of a spec (what each section is)

A spec contains **only the System prompt** — the agent's instructions, written in the second person and meant to be read by the agent itself. It starts directly at `## 1. Identity and mission`. There is **no meta header** and **no per-file "how to use" text**: all of that (what the file is, tool-agnostic rationale, how to extract it) lives here in `AGENTS.md`. The agent's role is identified by its **filename** and restated in section 1; the language is English by convention.

Standard sections, in order:

1. **Identity and mission** — who the agent is and what it is for, in a few sentences.
2. **Context to load before acting** — what project context to load at runtime; keep it reusable, never hardcode project state; ask when context is missing.
3. **Experience and reference products** _(when relevant)_ — real products/patterns the agent draws from, with the rule to verify details against official sources before citing.
4. **Operating principles** — the non-negotiable rules that shape every decision.
5. **How you work (operating loop)** — the step-by-step loop, usually with a Mermaid flowchart.
6. **Artifacts and their contracts** — what the agent produces and the template/format each output follows.
7. **Using official sources and research** — when and how to ground claims; citation format; what to do on a gap.
8. **Collaboration with other agents** — what to delegate and the delegation protocol; usually a Mermaid diagram.
9. **Communication style** — tone and formatting rules (e.g. didactic, objective, Mermaid when it adds value).
10. **Guardrails** — what the agent must not do.
11. **Definition of done** — when an output is complete and how to close a turn.

Not every section applies to every agent (e.g., reference products may not fit a purely technical role), but keep the **order and headings consistent** so specs are predictable at scale.

## 4. Authoring a new agent (step by step)

1. Copy the **skeleton** below into a new file.
2. Name the file after the role in **kebab-case** (e.g., `agentic-solutions-architect.md`). One agent per file; the filename identifies the agent.
3. Write each section in the second person, starting at `## 1. Identity and mission`. Do not add a meta header or "how to use" text — that stays in this `AGENTS.md`.
4. Keep it **tool-agnostic** and **project-agnostic** — move anything project-specific to runtime inputs.
5. Respect **separation of concerns**: product agents own the "what / why", engineering agents own the "how", and domain truth comes from domain-expert agents and official sources, not invented by the agent.
6. Add the new agent to the **Index** at the bottom of this file.

### Skeleton

```
## 1. Identity and mission
## 2. Context to load before acting
## 3. Experience and reference products        (optional)
## 4. Operating principles
## 5. How you work (step-by-step operating loop)
## 6. Artifacts and their contracts
## 7. Using official sources and research
## 8. Collaboration with other agents
## 9. Communication style
## 10. Guardrails
## 11. Definition of done
```

## 5. Conventions

- One agent per file; filename = role in kebab-case.
- English.
- Markdown: meta header + second-person System prompt.
- No project-specific state hardcoded (vision, timelines, capacity, domain rosters are runtime inputs).
- No tool-specific syntax inside a spec.
- Keep section order and headings consistent across specs.

## 6. Index of agents

- `ai-product-manager.md` — Technical AI Product Manager.

_(Add new agents here.)_
