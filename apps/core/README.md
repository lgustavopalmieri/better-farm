# core

Python FastAPI modular monolith — the AI-heavy bounded contexts of better-farm
(see `architecture/00-ADR-mvp-definition/00-mvp-architecture-overview.md`).

This is the initial scaffold: it exposes a single `/health` endpoint so the
server can be run and verified. Bounded contexts (`src/core/contexts/*`),
`shared_kernel`, and `platform` are added in later slices.

## Quick start (from the repo root)

The easiest way — Turborepo routes these to the Python toolchain for you:

```bash
# run the dev server (hot reload on http://localhost:8000)
pnpm --filter @better-farm/core dev

# run the tests
pnpm --filter @better-farm/core test
```

Then check the endpoint:

```bash
curl http://localhost:8000/health
# {"status":"ok","service":"core","version":"0.1.0"}
```

Interactive docs: http://localhost:8000/docs

## Layout

```
apps/core/
  pyproject.toml        # Poetry project (Python 3.13)
  package.json          # thin Turborepo wrapper (shells out to poetry)
  src/core/
    main.py             # create_app() factory + module-level `app`
    api/health.py       # GET /health
  tests/
    test_health.py
```

## Running with Poetry directly (from this directory)

Useful when you want to drive the toolchain without Turborepo:

```bash
poetry install
poetry run uvicorn core.main:app --reload --port 8000   # dev server
poetry run pytest                                        # tests
```
