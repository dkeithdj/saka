# Saka Backend

FastAPI backend for the Saka bouldering progress tracking app.

## Project Structure

```
src/saka/
├── __init__.py          # Package version
├── main.py              # FastAPI app entry point
├── database.py          # Database configuration
├── models/              # SQLAlchemy ORM models
│   ├── base.py          # Base model class
│   ├── gym.py           # Gym model
│   ├── route.py         # Route model
│   └── climb.py         # Climb model
├── schemas/             # Pydantic schemas for API
│   ├── gym.py           # Gym request/response schemas
│   ├── route.py         # Route request/response schemas
│   └── climb.py         # Climb request/response schemas
├── services/            # Business logic layer
│   ├── gym.py           # Gym service
│   ├── route.py         # Route service
│   └── climb.py         # Climb service
└── routers/             # API route handlers
    ├── gyms.py          # Gym endpoints
    ├── routes.py        # Route endpoints
    └── climbs.py        # Climb endpoints
```

## Setup

```sh
# Create virtual environment
uv venv

# Activate it
source .venv/bin/activate

# Install dependencies
uv sync
```

## Running

```sh
uvicorn saka.main:app --reload
```

The API will be available at http://localhost:8000

## API Endpoints

### Gyms

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/gyms` | List all gyms |
| POST | `/api/gyms` | Create a new gym |
| GET | `/api/gyms/{id}` | Get gym with route count |
| PATCH | `/api/gyms/{id}` | Update a gym |
| DELETE | `/api/gyms/{id}` | Delete a gym |

### Routes

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/routes` | List all routes (filter by `?gym_id=`) |
| POST | `/api/routes` | Create a new route |
| GET | `/api/routes/{id}` | Get route with climb stats |
| PATCH | `/api/routes/{id}` | Update a route |
| DELETE | `/api/routes/{id}` | Delete a route |

### Climbs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/climbs` | List climbs (filter by `?route_id=`, `?status=`) |
| POST | `/api/climbs` | Log a new climb |
| GET | `/api/climbs/recent` | Get recent climbs with route details |
| GET | `/api/climbs/{id}` | Get a specific climb |
| PATCH | `/api/climbs/{id}` | Update a climb |
| DELETE | `/api/climbs/{id}` | Delete a climb |

### Other

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/api/health` | Health check |

## API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Database

The app uses SQLite with async support via `aiosqlite`. The database file is stored at `data/saka.db` and is created automatically on first run.

To reset the database:
```sh
rm -rf data/saka.db
```

## Development

### Linting

```sh
uv run ruff check .
```

### Formatting

```sh
uv run ruff format .
```
