# Default recipe to list all available commands
default:
    @just --list

# Setup the entire project (backend + frontend)
setup: setup-backend setup-frontend

# Setup the backend
setup-backend:
    cd backend && uv venv && uv sync

# Setup the frontend
setup-frontend:
    cd frontend && pnpm install

# Start the backend development server
backend:
    cd backend && uv run uvicorn saka.main:app --reload

# Start the frontend development server
frontend:
    cd frontend && pnpm dev

# Start both backend and frontend (requires two terminals or use with &)
dev:
    @echo "Starting backend and frontend..."
    @echo "Run 'just backend' and 'just frontend' in separate terminals"

# Build the frontend for production
build-frontend:
    cd frontend && pnpm build

# Run backend linting with ruff
lint-backend:
    cd backend && uv run ruff check .

# Fix backend linting issues
lint-backend-fix:
    cd backend && uv run ruff check --fix .

# Format backend code with ruff
format-backend:
    cd backend && uv run ruff format .

# Check frontend types
check-frontend:
    cd frontend && pnpm check

# Clean all build artifacts and virtual environments
clean:
    rm -rf backend/.venv
    rm -rf backend/data
    rm -rf frontend/node_modules
    rm -rf frontend/dist

# Update backend dependencies
update-backend:
    cd backend && uv lock --upgrade && uv sync

# Update frontend dependencies
update-frontend:
    cd frontend && pnpm update

# Update all dependencies
update: update-backend update-frontend

# Reset the database
reset-db:
    rm -rf backend/data/saka.db
    @echo "Database reset. It will be recreated on next backend start."
