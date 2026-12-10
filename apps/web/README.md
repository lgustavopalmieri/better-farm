# @better-farm/web

React + TypeScript frontend for better-farm — the chat-centric, evidence-first
production copilot for small-scale and family farmers (architecture: `apps/web`
in ADR-0010).

## Stack

- **Vite** + **React 19** + **TypeScript** (strict).
- **Ant Design 6** for UI — one root `ConfigProvider` with global theme tokens
  and the `pt_BR` locale (active Brazil coverage package, NFR-14).
- **TanStack Router** (code-based) — the `/` route renders the landing hero.
- **Vitest** + **React Testing Library** + **jsdom** for component tests.
- **ESLint 10** + **Prettier** for linting/formatting.

## Scripts

| Command           | What it does                              |
| ----------------- | ----------------------------------------- |
| `pnpm dev`        | Start the Vite dev server (port 5173)     |
| `pnpm build`      | Type-check (`tsc -b`) then build for prod |
| `pnpm preview`    | Preview the production build (port 4173)  |
| `pnpm lint`       | Run ESLint                                |
| `pnpm format`     | Format with Prettier                      |
| `pnpm typecheck`  | Type-check without emitting               |
| `pnpm test`       | Run the test suite once (CI)              |
| `pnpm test:watch` | Run tests in watch mode                   |

Run from the repo root via Turborepo: `pnpm dev`, `pnpm build`, `pnpm lint`,
`pnpm test` (filter with `--filter @better-farm/web`).

## Deferred (added when the feature needs them)

The MVP chat and realtime layers are not scaffolded yet. When they land:

- **Chat / LLM streaming:** `@langchain/langgraph-sdk` (`useStream`) against the
  core FastAPI SSE endpoint, with `react-markdown` + KaTeX for message rendering.
- **Server state / realtime:** TanStack Query, Zustand, WebSocket client.
- **Testing depth:** MSW for API mocking, Playwright for end-to-end.

## Ant Design workflow

This app uses the offline `@ant-design/cli`. Before changing antd component code,
query the API (`pnpm antd:info <Component> --format json`); after changing it,
lint the files (`pnpm antd:lint <path> --format json`).
