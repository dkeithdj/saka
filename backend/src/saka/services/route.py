"""Route service for business logic."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from saka.models.climb import ClimbStatus
from saka.models.route import Route
from saka.schemas.route import RouteCreate, RouteUpdate, RouteWithStats


class RouteService:
    """Service for route-related operations."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self, gym_id: int | None = None) -> list[Route]:
        """Get all routes, optionally filtered by gym."""
        query = select(Route)
        if gym_id is not None:
            query = query.where(Route.gym_id == gym_id)
        query = query.order_by(Route.created_at.desc())
        result = await self.db.execute(query)
        return list(result.scalars().all())

    async def get_by_id(self, route_id: int) -> Route | None:
        """Get a route by ID."""
        query = select(Route).where(Route.id == route_id)
        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    async def get_with_stats(self, route_id: int) -> RouteWithStats | None:
        """Get a route with climb statistics."""
        query = (
            select(Route)
            .where(Route.id == route_id)
            .options(selectinload(Route.climbs))
        )
        result = await self.db.execute(query)
        route = result.scalar_one_or_none()

        if route is None:
            return None

        climb_count = len(route.climbs)
        is_flashed = any(c.status == ClimbStatus.FLASHED for c in route.climbs)
        is_topped = is_flashed or any(
            c.status == ClimbStatus.TOPPED for c in route.climbs
        )

        return RouteWithStats(
            id=route.id,
            gym_id=route.gym_id,
            name=route.name,
            difficulty=route.difficulty,
            photo_url=route.photo_url,
            notes=route.notes,
            created_at=route.created_at,
            climb_count=climb_count,
            is_flashed=is_flashed,
            is_topped=is_topped,
        )

    async def create(self, data: RouteCreate) -> Route:
        """Create a new route."""
        route = Route(
            gym_id=data.gym_id,
            name=data.name,
            difficulty=data.difficulty,
            photo_url=data.photo_url,
            notes=data.notes,
        )
        self.db.add(route)
        await self.db.flush()
        await self.db.refresh(route)
        return route

    async def update(self, route_id: int, data: RouteUpdate) -> Route | None:
        """Update an existing route."""
        route = await self.get_by_id(route_id)
        if route is None:
            return None

        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(route, field, value)

        await self.db.flush()
        await self.db.refresh(route)
        return route

    async def delete(self, route_id: int) -> bool:
        """Delete a route. Returns True if deleted, False if not found."""
        route = await self.get_by_id(route_id)
        if route is None:
            return False

        await self.db.delete(route)
        await self.db.flush()
        return True
