"""API routes for Route management."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from saka.database import get_db
from saka.schemas.route import RouteCreate, RouteResponse, RouteUpdate, RouteWithStats
from saka.services.route import RouteService

router = APIRouter(prefix="/routes", tags=["routes"])


@router.get("", response_model=list[RouteResponse])
async def list_routes(
    gym_id: int | None = None,
    db: AsyncSession = Depends(get_db),
) -> list[RouteResponse]:
    """Get all routes, optionally filtered by gym."""
    service = RouteService(db)
    routes = await service.get_all(gym_id=gym_id)
    return [RouteResponse.model_validate(r) for r in routes]


@router.get("/{route_id}", response_model=RouteWithStats)
async def get_route(
    route_id: int,
    db: AsyncSession = Depends(get_db),
) -> RouteWithStats:
    """Get a specific route with climb statistics."""
    service = RouteService(db)
    route = await service.get_with_stats(route_id)
    if route is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Route with id {route_id} not found",
        )
    return route


@router.post("", response_model=RouteResponse, status_code=status.HTTP_201_CREATED)
async def create_route(
    data: RouteCreate,
    db: AsyncSession = Depends(get_db),
) -> RouteResponse:
    """Create a new route."""
    service = RouteService(db)
    route = await service.create(data)
    return RouteResponse.model_validate(route)


@router.patch("/{route_id}", response_model=RouteResponse)
async def update_route(
    route_id: int,
    data: RouteUpdate,
    db: AsyncSession = Depends(get_db),
) -> RouteResponse:
    """Update an existing route."""
    service = RouteService(db)
    route = await service.update(route_id, data)
    if route is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Route with id {route_id} not found",
        )
    return RouteResponse.model_validate(route)


@router.delete("/{route_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_route(
    route_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Delete a route."""
    service = RouteService(db)
    deleted = await service.delete(route_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Route with id {route_id} not found",
        )
