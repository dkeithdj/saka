"""API routes for climb operations."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from saka.database import get_db
from saka.models.climb import ClimbStatus
from saka.schemas.climb import ClimbCreate, ClimbResponse, ClimbUpdate, ClimbWithRoute
from saka.services.climb import ClimbService

router = APIRouter(prefix="/climbs", tags=["climbs"])


@router.get("", response_model=list[ClimbResponse])
async def list_climbs(
    route_id: int | None = None,
    status: ClimbStatus | None = None,
    limit: int = 100,
    offset: int = 0,
    db: AsyncSession = Depends(get_db),
) -> list[ClimbResponse]:
    """Get all climbs with optional filtering."""
    service = ClimbService(db)
    climbs = await service.get_all(
        limit=limit,
        offset=offset,
        route_id=route_id,
        status=status,
    )
    return [ClimbResponse.model_validate(c) for c in climbs]


@router.post("", response_model=ClimbResponse, status_code=status.HTTP_201_CREATED)
async def create_climb(
    data: ClimbCreate,
    db: AsyncSession = Depends(get_db),
) -> ClimbResponse:
    """Log a new climb."""
    service = ClimbService(db)
    climb = await service.create(data)
    return ClimbResponse.model_validate(climb)


@router.get("/recent", response_model=list[ClimbWithRoute])
async def get_recent_climbs(
    limit: int = 10,
    db: AsyncSession = Depends(get_db),
) -> list[ClimbWithRoute]:
    """Get recent climbs with route details."""
    service = ClimbService(db)
    climbs = await service.get_recent(limit=limit)
    return [
        ClimbWithRoute(
            id=c.id,
            route_id=c.route_id,
            status=c.status,
            notes=c.notes,
            climbed_at=c.climbed_at,
            created_at=c.created_at,
            route_name=c.route.name,
            route_difficulty=c.route.difficulty,
            gym_name=c.route.gym.name if c.route.gym else "Unknown",
        )
        for c in climbs
    ]


@router.get("/{climb_id}", response_model=ClimbResponse)
async def get_climb(
    climb_id: int,
    db: AsyncSession = Depends(get_db),
) -> ClimbResponse:
    """Get a specific climb by ID."""
    service = ClimbService(db)
    climb = await service.get_by_id(climb_id)
    if not climb:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Climb not found",
        )
    return ClimbResponse.model_validate(climb)


@router.patch("/{climb_id}", response_model=ClimbResponse)
async def update_climb(
    climb_id: int,
    data: ClimbUpdate,
    db: AsyncSession = Depends(get_db),
) -> ClimbResponse:
    """Update an existing climb."""
    service = ClimbService(db)
    climb = await service.update(climb_id, data)
    if not climb:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Climb not found",
        )
    return ClimbResponse.model_validate(climb)


@router.delete("/{climb_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_climb(
    climb_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Delete a climb."""
    service = ClimbService(db)
    deleted = await service.delete(climb_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Climb not found",
        )
