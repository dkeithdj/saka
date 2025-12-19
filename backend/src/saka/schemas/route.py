from datetime import datetime

from pydantic import BaseModel, ConfigDict


class RouteBase(BaseModel):
    """Base schema for Route with common fields."""

    name: str
    difficulty: str
    photo_url: str | None = None
    notes: str | None = None


class RouteCreate(RouteBase):
    """Schema for creating a new route."""

    gym_id: int


class RouteUpdate(BaseModel):
    """Schema for updating a route. All fields optional."""

    name: str | None = None
    difficulty: str | None = None
    photo_url: str | None = None
    notes: str | None = None


class RouteResponse(RouteBase):
    """Schema for route responses."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    gym_id: int
    created_at: datetime


class RouteWithStats(RouteResponse):
    """Route with climb statistics."""

    climb_count: int = 0
    is_flashed: bool = False
    is_topped: bool = False
