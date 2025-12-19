"""API routes for gym management."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from saka.database import get_db
from saka.schemas.gym import GymCreate, GymResponse, GymUpdate, GymWithRoutes
from saka.services.gym import GymService

router = APIRouter(prefix="/gyms", tags=["gyms"])


@router.get("", response_model=list[GymResponse])
async def list_gyms(db: AsyncSession = Depends(get_db)) -> list[GymResponse]:
    """Get all gyms."""
    service = GymService(db)
    gyms = await service.get_all()
    return [GymResponse.model_validate(g) for g in gyms]


@router.post("", response_model=GymResponse, status_code=status.HTTP_201_CREATED)
async def create_gym(
    data: GymCreate,
    db: AsyncSession = Depends(get_db),
) -> GymResponse:
    """Create a new gym."""
    service = GymService(db)
    gym = await service.create(data)
    return GymResponse.model_validate(gym)


@router.get("/{gym_id}", response_model=GymWithRoutes)
async def get_gym(
    gym_id: int,
    db: AsyncSession = Depends(get_db),
) -> GymWithRoutes:
    """Get a gym by ID with route count."""
    service = GymService(db)
    gym = await service.get_by_id(gym_id)
    if not gym:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Gym with id {gym_id} not found",
        )

    route_count = await service.get_route_count(gym_id)
    return GymWithRoutes(
        id=gym.id,
        name=gym.name,
        location=gym.location,
        grading_system=gym.grading_system,
        grades=gym.grades,
        created_at=gym.created_at,
        route_count=route_count,
    )


@router.patch("/{gym_id}", response_model=GymResponse)
async def update_gym(
    gym_id: int,
    data: GymUpdate,
    db: AsyncSession = Depends(get_db),
) -> GymResponse:
    """Update a gym."""
    service = GymService(db)
    gym = await service.update(gym_id, data)
    if not gym:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Gym with id {gym_id} not found",
        )
    return GymResponse.model_validate(gym)


@router.delete("/{gym_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_gym(
    gym_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Delete a gym."""
    service = GymService(db)
    deleted = await service.delete(gym_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Gym with id {gym_id} not found",
        )
