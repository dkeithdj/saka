from datetime import datetime

from pydantic import BaseModel, ConfigDict

from saka.models.climb import ClimbStatus


class ClimbBase(BaseModel):
    """Base schema for climb data."""

    route_id: int
    status: ClimbStatus
    notes: str | None = None
    climbed_at: datetime | None = None


class ClimbCreate(ClimbBase):
    """Schema for creating a new climb."""

    pass


class ClimbUpdate(BaseModel):
    """Schema for updating a climb."""

    status: ClimbStatus | None = None
    notes: str | None = None
    climbed_at: datetime | None = None


class ClimbResponse(ClimbBase):
    """Schema for climb response."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime


class ClimbWithRoute(ClimbResponse):
    """Climb response with route details."""

    route_name: str
    route_difficulty: str
    gym_name: str
