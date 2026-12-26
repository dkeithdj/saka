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

### API
- **Hono** with TypeScript
- **SQLite**: Cloudflare D1 on Workers, `node:sqlite` on plain Node

The original FastAPI version is still in `backend/` but is no longer used.

### Development
- **Nix Flakes** for an optional dev environment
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
├── worker/                 # Hono API
│   ├── src/
│   │   ├── routes/        # API route handlers
│   │   ├── index.ts       # Cloudflare Workers entry point
│   │   └── server.ts      # Node entry point
│   └── migrations/        # SQL migrations
├── backend/                # Original FastAPI backend (unused)
├── justfile               # Task runner commands
└── flake.nix              # Nix dev environment
```

## Getting Started

You need Node 22+, pnpm and [just](https://github.com/casey/just). If you use Nix, `nix develop` provides them.

```sh
just setup       # Install worker and frontend dependencies
just db-migrate  # Create the local database
just worker      # Start the API on http://localhost:8787
just frontend    # Start the UI on http://localhost:5173 (separate terminal)
```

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
| GET | `/api/climbs/{id}` | Get a climb |
| PATCH | `/api/climbs/{id}` | Update a climb |
| DELETE | `/api/climbs/{id}` | Delete a climb |

## Development

```sh
just check-frontend  # Type check the frontend
just db-reset        # Delete and recreate the local database
```

## License

MIT