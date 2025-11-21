from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, JSON
from app.models import Base, Unit


class StatProfile(Base):
    __tablename__ = 'stat_profiles'

    id: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[Optional[str]] = mapped_column()  
    type: Mapped[Optional[str]] = mapped_column() 
    unit_id: Mapped[Optional[str]] = mapped_column(ForeignKey('units.id'))
    stats: Mapped[dict] = mapped_column(JSON)

    unit: Mapped[Optional["Unit"]] = relationship(back_populates="stats")