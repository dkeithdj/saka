"""Pydantic schemas for API request/response validation."""

from saka.schemas.climb import (
    ClimbBase,
    ClimbCreate,
    ClimbResponse,
    ClimbUpdate,
    ClimbWithRoute,
)
from saka.schemas.gym import (
    GymBase,
    GymCreate,
    GymResponse,
    GymUpdate,
    GymWithRoutes,
)
from saka.schemas.route import (
    RouteBase,
    RouteCreate,
    RouteResponse,
    RouteUpdate,
    RouteWithStats,
)

__all__ = [
    # Climb schemas
    "ClimbBase",
    "ClimbCreate",
    "ClimbResponse",
    "ClimbUpdate",
    "ClimbWithRoute",
    # Gym schemas
    "GymBase",
    "GymCreate",
    "GymResponse",
    "GymUpdate",
    "GymWithRoutes",
    # Route schemas
    "RouteBase",
    "RouteCreate",
    "RouteResponse",
    "RouteUpdate",
    "RouteWithStats",
]
