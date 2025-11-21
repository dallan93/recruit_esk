from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Float
from app.models import Base, Unit

class Cost(Base):
    __tablename__ = 'costs'

    id: Mapped[int] = mapped_column(primary_key=True)
    type: Mapped[Optional[str]] = mapped_column()  # e.g., "points"
    value: Mapped[Optional[float]] = mapped_column(Float)
    unit_id: Mapped[Optional[str]] = mapped_column(ForeignKey('units.id'))

    unit: Mapped[Optional["Unit"]] = relationship(back_populates="costs")