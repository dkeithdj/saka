# Default recipe to list all available commands
default:
    @just --list

# Setup the entire project (worker + frontend)
setup: setup-worker setup-frontend

# Setup the Cloudflare Worker
setup-worker:
    cd worker && pnpm install

# Setup the frontend
setup-frontend:
    cd frontend && pnpm install

# Apply D1 migrations locally (run once after setup)
db-migrate:
    cd worker && pnpm db:migrate:local

# Reset local D1 database by re-running migrations
db-reset:
    rm -rf worker/.wrangler/state/v3/d1
    cd worker && pnpm db:migrate:local

# Start the worker development server (API on http://localhost:8787)
worker:
    cd worker && pnpm dev

# Start the frontend development server (proxies /api to worker)
frontend:
    cd frontend && pnpm dev

# Start both (requires two terminals)
dev:
    @echo "Run in separate terminals:"
    @echo "  just worker    (starts API on :8787)"
    @echo "  just frontend  (starts UI on :5173)"

# Build the frontend for production
build-frontend:
    cd frontend && pnpm build

# Deploy worker to Cloudflare (run 'wrangler d1 create saka' first)
deploy-worker:
    cd worker && pnpm wrangler d1 migrations apply saka && pnpm deploy

# Deploy frontend to Cloudflare Pages
deploy-frontend: build-frontend
    cd frontend && pnpm wrangler pages deploy dist --project-name saka

# Check frontend types
check-frontend:
    cd frontend && pnpm check

# Clean all build artifacts
clean:
    rm -rf worker/node_modules
    rm -rf worker/.wrangler
    rm -rf frontend/node_modules
    rm -rf frontend/dist

# Update worker dependencies
update-worker:
    cd worker && pnpm update

# Update frontend dependencies
update-frontend:
    cd frontend && pnpm update

# Update all dependencies
update: update-worker update-frontend
