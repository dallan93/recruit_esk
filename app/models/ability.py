from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Text
from app.models import Base, Unit

class Ability(Base):
    __tablename__ = 'abilities'

    id: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[Optional[str]] = mapped_column()
    description: Mapped[Optional[str]] = mapped_column(Text)
    unit_id: Mapped[Optional[str]] = mapped_column(ForeignKey('units.id'))

    unit: Mapped[Optional["Unit"]] = relationship(back_populates="abilities")