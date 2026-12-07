# ADR-0010 — Turborepo polyglot monorepo

- **Status:** Accepted
- **Date:** 2025-12
- **Relates to:** ADR-0001 (modular monolith), ADR-0002 (polyglot), ADR-0008 (independent deployables)

## Context

The system spans a React/TypeScript frontend, a Python backend, Go services, and a language-neutral contracts package — built by one person. A single repository makes cross-language changes atomic (a contract change and its consumers land together), keeps one place for tooling and CI, and lets the frontend share generated types with the backends. Turborepo is the operator's chosen monorepo orchestrator.

## Decision

Use **one monorepo orchestrated by Turborepo** (with pnpm workspaces). Layout:

- `apps/` — independently deployable units: `web` (React/TS), `core` (Python FastAPI monolith), `monitoring` (Go), `marketplace` (Go, post-MVP stub).
- `packages/contracts/` — the **single source of truth** for event schemas (CloudEvents + JSON Schema/protobuf), the OpenFGA ReBAC model, and OpenAPI specs; **codegen** produces TS, Python, and Go types from it.
- `packages/` also holds shared TS tooling (tsconfig, eslint).
- `infra/` — Terraform.

Turborepo runs the task graph (`build` / `test` / `lint` / `dev`) across apps and caches results. Editing `contracts` reruns dependents' codegen and tests through the task graph.

## Consequences

**Positive**
- One clone, one tooling setup, one CI entry point; atomic cross-language changes.
- The contracts package is shared and codegen-driven, so Python and Go can never silently drift from the TS frontend's view of an event or API.
- Turborepo caching speeds up the TS parts of CI.

**Negative / honest caveat**
- **Turborepo is JS-first.** The Python and Go apps are wrapped as Turbo tasks that shell out to their native toolchains (uv/poetry, `go`); Turbo caches at task-I/O granularity and does **not** understand Python/Go dependency graphs. Language-native tooling still does the real build and dependency resolution.
- A thin `package.json` per non-JS app is needed so Turborepo can see its tasks.

## How it stays swappable

This is repository tooling, not architecture. Turborepo can be replaced by Make, Nx, or Bazel without touching application code — the `apps/` + `packages/` boundaries and the contracts-as-source-of-truth are what matter. The monorepo organizes source only; each app remains independently deployable (ADR-0008), so it does not reintroduce deployment coupling.
