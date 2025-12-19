from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from saka.models.base import Base

if TYPE_CHECKING:
    from saka.models.route import Route


class Gym(Base):
    """A climbing gym with its own grading system."""

    __tablename__ = "gyms"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    location: Mapped[str | None] = mapped_column(String(255), nullable=True)
    grading_system: Mapped[str] = mapped_column(
        String(50), nullable=False, default="v-scale"
    )  # e.g., "v-scale", "font", "gym-custom"
    grades: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )  # JSON string of available grades for custom systems
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )

    # Relationships
    routes: Mapped[list["Route"]] = relationship(
        "Route", back_populates="gym", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Gym(id={self.id}, name='{self.name}')>"
