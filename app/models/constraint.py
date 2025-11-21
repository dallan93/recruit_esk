from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Float
from app.models import Base, Unit

class Constraint(Base):
    __tablename__ = 'constraints'
    id: Mapped[int] = mapped_column(primary_key=True)
    type: Mapped[Optional[str]] = mapped_column() 
    value: Mapped[Optional[float]] = mapped_column(Float)
    scope: Mapped[Optional[str]] = mapped_column()
    unit_id: Mapped[Optional[str]] = mapped_column(ForeignKey('units.id'))

    unit: Mapped[Optional["Unit"]] = relationship(back_populates="constraints")