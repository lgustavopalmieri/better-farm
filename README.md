# better-farm

Monorepo: `apps/core` (Python/FastAPI), `apps/web` (React/Vite), `infra/dev` (Docker Compose dev stack).

## Run

Requires Docker, Node >= 22.13 + pnpm 11.22, Python 3.13 + Poetry.

```bash
pnpm install && (cd apps/core && poetry install)   # first time only
pnpm dev:local
```

`pnpm dev:local` brings up the stack, migrates, provisions OpenFGA, and runs API + relay + consumer + web. `Ctrl-C` stops everything.

| Service          | URL                   |
| ---------------- | --------------------- |
| Web              | http://localhost:5173 |
| API              | http://localhost:8000 |
| Mailpit (emails) | http://localhost:8025 |
