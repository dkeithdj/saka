"""Service layer for Gym operations."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from saka.models.gym import Gym
from saka.models.route import Route
from saka.schemas.gym import GymCreate, GymUpdate


class GymService:
    """Service for managing gyms."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, data: GymCreate) -> Gym:
        """Create a new gym."""
        gym = Gym(**data.model_dump())
        self.db.add(gym)
        await self.db.flush()
        await self.db.refresh(gym)
        return gym

    async def get_by_id(self, gym_id: int) -> Gym | None:
        """Get a gym by ID."""
        result = await self.db.execute(select(Gym).where(Gym.id == gym_id))
        return result.scalar_one_or_none()

    async def get_all(self) -> list[Gym]:
        """Get all gyms ordered by name."""
        result = await self.db.execute(select(Gym).order_by(Gym.name))
        return list(result.scalars().all())

    async def get_with_routes(self, gym_id: int) -> Gym | None:
        """Get a gym with all its routes loaded."""
        query = select(Gym).where(Gym.id == gym_id).options(selectinload(Gym.routes))
        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    async def get_route_count(self, gym_id: int) -> int:
        """Get the number of routes for a gym."""
        result = await self.db.execute(
            select(func.count(Route.id)).where(Route.gym_id == gym_id)
        )
        return result.scalar() or 0

    async def update(self, gym_id: int, data: GymUpdate) -> Gym | None:
        """Update an existing gym."""
        gym = await self.get_by_id(gym_id)
        if not gym:
            return None

        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(gym, field, value)

        await self.db.flush()
        await self.db.refresh(gym)
        return gym

    async def delete(self, gym_id: int) -> bool:
        """Delete a gym by ID. Returns True if deleted, False if not found."""
        gym = await self.get_by_id(gym_id)
        if not gym:
            return False

        await self.db.delete(gym)
        await self.db.flush()
        return True
