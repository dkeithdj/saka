from datetime import datetime
from typing import TYPE_CHECKING

from saka.models.base import Base
from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from saka.models.climb import Climb
    from saka.models.gym import Gym


class Route(Base):
    __tablename__ = "routes"

    id: Mapped[int] = mapped_column(primary_key=True)
    gym_id: Mapped[int] = mapped_column(ForeignKey("gyms.id"), index=True)
    name: Mapped[str] = mapped_column(String(255))
    difficulty: Mapped[str] = mapped_column(String(50))  # Uses gym's grading system
    photo_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationships
    gym: Mapped["Gym"] = relationship("Gym", back_populates="routes")
    climbs: Mapped[list["Climb"]] = relationship(
        "Climb", back_populates="route", cascade="all, delete-orphan"
    )
