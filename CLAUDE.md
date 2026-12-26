# CLAUDE.md

Saka is a bouldering progress tracker: gyms have routes, routes have climbs (`topped` or `flashed`). It has no auth, so anyone who can reach the API can read, edit and delete everything.

## Layout

- `frontend/`: Svelte 5 (runes) + Vite SPA. `src/App.svelte` holds all view state and navigation, there is no router. API calls go through `src/lib/api/`, always to the relative path `/api`.
- `worker/`: the live API, Hono + SQLite. The handlers in `src/routes/` run under two entry points:
  - `src/index.ts`: Cloudflare Workers with D1. This is what `just worker` runs.
  - `src/server.ts`: plain Node, used by `worker/Dockerfile`. `src/d1-node.ts` wraps `node:sqlite` in the D1 interface.
- `backend/`: the original FastAPI API, replaced by `worker/`. Nothing runs it any more. Don't add features there.

## Rules

- A new router must be mounted in both `src/index.ts` and `src/server.ts`.
- `d1-node.ts` only implements `prepare` with `bind`, `first`, `all` and `run`. `batch` and `exec` are stubs that silently do nothing, so implement them before using them.
- Schema changes are new numbered files in `worker/migrations/`; never edit an applied one. Wrangler applies them for D1, `src/migrate.ts` applies them when the Node server starts.
- `frontend/src/lib/types/index.ts` is kept in sync with the API by hand.
- The repo is public. Keep secrets, hostnames and other infrastructure details out of it.

## Environment

Nix is optional and nothing may depend on it. Without it you need Node 22+, pnpm and just. Each package pins pnpm through `packageManager`, because pnpm 11+ ignores `pnpm.onlyBuiltDependencies` in `package.json` and the install fails. The same version is pinned in `worker/Dockerfile`.

## Commands

```sh
just setup           # install worker and frontend dependencies
just db-migrate      # create the local D1 database, once after setup
just worker          # API on :8787
just frontend        # UI on :5173, proxies /api to :8787
just check-frontend  # svelte-check + tsc
just build-frontend
cd worker && pnpm exec tsc -p tsconfig.json && pnpm exec tsc -p tsconfig.node.json
```

There are no automated tests. After changing the API, exercise the endpoints against a running `just worker`.

## Deployment

It will be deployed to a cloud platform of its own. The platform is not settled, and neither path below has been used for a real deploy:

- Cloudflare: `database_id` in `worker/wrangler.toml` is a placeholder. `just deploy-worker` is broken: `pnpm deploy` is a pnpm built-in, so it needs `pnpm run deploy`, and the migration needs `--remote`. `just deploy-frontend` needs wrangler, which `frontend/` does not have. The frontend's host must also route `/api` to the worker.
- Containers: `docker-compose.yml` runs the Node server on :8000 behind nginx on :8080. Run `docker compose run --rm build` first to build the frontend. SQLite lives at `DB_PATH` (`/data/saka.db`) and needs a persistent volume and a single replica.

## Knowledge graph

`graphify-out/` is not committed. In a fresh clone, run `graphify update .` to build it. The graph misses most of what is inside `.svelte` and `.sql` files, so read those directly, and many of its top nodes belong to the unused `backend/`.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- For codebase questions, first run `graphify query "<question>"` when graphify-out/graph.json exists. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
