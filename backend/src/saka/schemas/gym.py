from datetime import datetime

from pydantic import BaseModel, ConfigDict


class GymBase(BaseModel):
    """Base schema with common Gym fields."""

    name: str
    location: str | None = None
    grading_system: str = "v-scale"
    grades: str | None = None  # JSON string for custom grading systems


class GymCreate(GymBase):
    """Schema for creating a new gym."""

    pass


class GymUpdate(BaseModel):
    """Schema for updating a gym. All fields optional."""

    name: str | None = None
    location: str | None = None
    grading_system: str | None = None
    grades: str | None = None


class GymResponse(GymBase):
    """Schema for gym responses."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime


class GymWithRoutes(GymResponse):
    """Gym with count of routes."""

    route_count: int = 0
