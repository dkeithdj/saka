"""Service layer for Climb operations."""

from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from saka.models import Climb, ClimbStatus
from saka.models.route import Route
from saka.schemas.climb import ClimbCreate, ClimbUpdate


class ClimbService:
    """Service for managing climb records."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, data: ClimbCreate) -> Climb:
        """Create a new climb record."""
        climb = Climb(
            route_id=data.route_id,
            status=data.status,
            notes=data.notes,
            climbed_at=data.climbed_at or datetime.utcnow(),
        )
        self.db.add(climb)
        await self.db.flush()
        await self.db.refresh(climb)
        return climb

    async def get_by_id(self, climb_id: int) -> Climb | None:
        """Get a climb by ID."""
        result = await self.db.execute(
            select(Climb).options(joinedload(Climb.route)).where(Climb.id == climb_id)
        )
        return result.scalar_one_or_none()

    async def get_all(
        self,
        limit: int = 100,
        offset: int = 0,
        route_id: int | None = None,
        status: ClimbStatus | None = None,
    ) -> list[Climb]:
        """Get all climbs with optional filtering."""
        query = select(Climb).options(joinedload(Climb.route))

        if route_id is not None:
            query = query.where(Climb.route_id == route_id)
        if status is not None:
            query = query.where(Climb.status == status)

        query = query.order_by(Climb.climbed_at.desc()).offset(offset).limit(limit)
        result = await self.db.execute(query)
        return list(result.scalars().all())

    async def update(self, climb_id: int, data: ClimbUpdate) -> Climb | None:
        """Update an existing climb."""
        climb = await self.get_by_id(climb_id)
        if not climb:
            return None

        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(climb, field, value)

        await self.db.flush()
        await self.db.refresh(climb)
        return climb

    async def delete(self, climb_id: int) -> bool:
        """Delete a climb by ID."""
        climb = await self.get_by_id(climb_id)
        if not climb:
            return False

        await self.db.delete(climb)
        await self.db.flush()
        return True

    async def get_by_route(self, route_id: int) -> list[Climb]:
        """Get all climbs for a specific route."""
        return await self.get_all(route_id=route_id)

    async def get_recent(self, limit: int = 10) -> list[Climb]:
        """Get recent climbs with route and gym information."""
        query = (
            select(Climb)
            .options(joinedload(Climb.route).joinedload(Route.gym))
            .order_by(Climb.climbed_at.desc())
            .limit(limit)
        )
        result = await self.db.execute(query)
        return list(result.scalars().all())
