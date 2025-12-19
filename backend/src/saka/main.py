"""Main FastAPI application entry point for Saka bouldering app."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from saka.database import engine
from saka.models.base import Base
from saka.routers import climbs_router, gyms_router, routes_router


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Handle application startup and shutdown."""
    # Create database tables on startup
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Cleanup on shutdown (if needed)
    await engine.dispose()


app = FastAPI(
    title="Saka",
    description="Bouldering progress tracking app",
    version="0.1.0",
    lifespan=lifespan,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite dev server
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(gyms_router, prefix="/api")
app.include_router(routes_router, prefix="/api")
app.include_router(climbs_router, prefix="/api")


@app.get("/")
async def root() -> dict[str, str]:
    """Root endpoint."""
    return {"message": "Welcome to Saka - Bouldering Progress Tracker"}


@app.get("/api/health")
async def health_check() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "healthy"}


def run() -> None:
    """Run the application with uvicorn."""
    uvicorn.run("saka.main:app", host="0.0.0.0", port=8000, reload=True)


if __name__ == "__main__":
    run()
