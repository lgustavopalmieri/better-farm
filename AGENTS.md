# AGENTS.md

Rules for agents working on this project.

## 1. Announce agents and skills in use

Whenever an agent or skill is used — whether selected by me or triggered automatically — the agent must, when starting the work, state what is being used and then proceed with the task.

Format:

- One agent: `Agent <name> working.`
- Multiple agents in parallel: `Agents <name> and <name> working in parallel.`
- With skills: add `with skills <name>, <name>...`

Examples:

- `Agent wf-coder working.`
- `Agents wf-coder and wf-design working in parallel with skills foo, bar.`

## 2. Do not write comments or READMEs unless asked

Do not add code comments (JSDoc or explanatory inline comments) or create README files unless I explicitly ask for them.

Exception: functional directives that tooling requires are allowed when needed — for example `/// <reference ... />`, `@ts-expect-error`, `@type` JSDoc on config files, and `eslint-disable`.
