from datetime import datetime
from enum import Enum
from typing import TYPE_CHECKING

from saka.models.base import Base
from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from saka.models.route import Route


class ClimbStatus(str, Enum):
    TOPPED = "topped"
    FLASHED = "flashed"


class Climb(Base):
    __tablename__ = "climbs"

    id: Mapped[int] = mapped_column(primary_key=True)
    route_id: Mapped[int] = mapped_column(ForeignKey("routes.id"))
    status: Mapped[ClimbStatus] = mapped_column(String(20))
    notes: Mapped[str | None] = mapped_column(String(500), nullable=True)
    climbed_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationships
    route: Mapped["Route"] = relationship(back_populates="climbs")
