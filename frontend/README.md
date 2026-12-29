# VERITYOPS frontend

React 18 + TypeScript dashboard foundation, built with Vite and React Router.

## Setup

From the repository root:

```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```

The CI workflow generates and checks the npm lockfile with Node 22. Once `frontend/package-lock.json` is committed, use `npm ci` for clean installs. Use `npm install` when intentionally changing dependencies and regenerate/commit the lockfile. The API base URL is public browser configuration: set `VITE_API_BASE_URL` to the backend's versioned API URL. Do not put API keys, credentials, or other secrets in Vite environment variables; values prefixed with `VITE_` are exposed to the browser bundle.

## Commands

```bash
npm run dev
npm run lint
npm run typecheck
npm test
npm run build
```

## Routes

- `/` — workspace overview
- `/projects` — project management
- `/traces` — trace explorer
- `/evaluations` — evaluation results
- `/findings` — investigation queue
- `/settings` — workspace settings
- `/access-denied` — access-denied state
- unknown paths — not-found state

Authentication and project data loading are intentionally represented by a clean shell/state boundary. This foundation does not pretend to provide authentication before the backend identity and session contract exists.

## UI foundation

- Shared design tokens live in `src/styles/tokens.css`.
- Global shell and responsive layout live in `src/layouts/AppLayout.tsx`.
- Reusable state, button, and semantic table primitives live in `src/components/`.
- Typed API access lives in `src/lib/api.ts`.
- Tests use Vitest and React Testing Library in jsdom.
