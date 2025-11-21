# app/models/faction.py
from typing import List
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.ext.associationproxy import association_proxy
from app.db.models import Base, Unit

class Faction(Base):
    __tablename__ = 'factions'

    id: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    revision: Mapped[int] = mapped_column()
    
    units: Mapped[List["Unit"]] = relationship(back_populates="faction")