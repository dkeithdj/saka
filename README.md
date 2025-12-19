# Saka - Bouldering Progress Tracker

A simple app to track your bouldering progress. Log your climbs, track routes at different gyms, and see your improvement over time.

## Features

- **Gyms**: Add climbing gyms with their grading systems
- **Routes**: Log routes at each gym with difficulty and optional photos
- **Climbs**: Track your attempts - mark routes as "Topped" or "Flashed"
- **Progress**: View your climbing history

## Tech Stack

### Frontend
- **Svelte 5** with TypeScript
- **Vite** for development and building
- **pnpm** as package manager

### Backend
- **FastAPI** for REST API
- **SQLAlchemy** with async SQLite
- **Python 3.13+**
- **uv** for dependency management

### Development
- **Nix Flakes** for reproducible dev environment
- **Just** as task runner

## Project Structure

```
.
├── frontend/               # Svelte frontend
│   ├── src/
│   │   ├── lib/
│   │   │   ├── api/       # API client modules
│   │   │   ├── components/# Reusable Svelte components
│   │   │   └── types/     # TypeScript type definitions
│   │   ├── App.svelte     # Main application
│   │   └── main.ts        # Entry point
│   └── ...
├── backend/                # FastAPI backend
│   ├── src/saka/
│   │   ├── models/        # SQLAlchemy models
│   │   ├── schemas/       # Pydantic schemas
│   │   ├── services/      # Business logic
│   │   ├── routers/       # API endpoints
│   │   ├── database.py    # Database config
│   │   └── main.py        # FastAPI app
│   └── ...
├── justfile               # Task runner commands
└── flake.nix              # Nix dev environment
```

## Getting Started

### Using Nix (Recommended)

```sh
nix develop
```

This sets up Python, Node.js, and all dependencies automatically.

### Using Just

```sh
just --list      # Show all commands
just setup       # Setup backend and frontend
just backend     # Start backend server
just frontend    # Start frontend dev server
```

### Manual Setup

#### Backend

```sh
cd backend
uv venv && uv sync
uv run uvicorn saka.main:app --reload
```

API available at http://localhost:8000

#### Frontend

```sh
cd frontend
pnpm install
pnpm dev
```

App available at http://localhost:5173

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/gyms` | List all gyms |
| POST | `/api/gyms` | Create a gym |
| GET | `/api/gyms/{id}` | Get gym with route count |
| PATCH | `/api/gyms/{id}` | Update a gym |
| DELETE | `/api/gyms/{id}` | Delete a gym |
| GET | `/api/routes` | List routes (filter by gym_id) |
| POST | `/api/routes` | Create a route |
| GET | `/api/routes/{id}` | Get route with climb stats |
| PATCH | `/api/routes/{id}` | Update a route |
| DELETE | `/api/routes/{id}` | Delete a route |
| GET | `/api/climbs` | List climbs |
| POST | `/api/climbs` | Log a climb |
| GET | `/api/climbs/recent` | Get recent climbs |
| DELETE | `/api/climbs/{id}` | Delete a climb |

API docs: http://localhost:8000/docs

## Development

### Linting & Formatting

```sh
just lint-backend      # Run ruff linter
just format-backend    # Format Python code
just check-frontend    # TypeScript type check
```

### Database

SQLite database is stored at `backend/data/saka.db`

```sh
just reset-db          # Delete database (recreated on startup)
```

## License

MIT