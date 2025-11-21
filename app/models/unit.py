from typing import List, Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.ext.associationproxy import association_proxy
from sqlalchemy import ForeignKey
from app.models import Base, Faction, Keyword, StatProfile, Ability, Constraint, Cost, RuleLink

class Unit(Base):
    __tablename__ = 'units'

    id: Mapped[str] = mapped_column(primary_key=True) 
    name: Mapped[str] = mapped_column()
    type: Mapped[Optional[str]] = mapped_column()
    hidden: Mapped[bool] = mapped_column(default=False)
    faction_id: Mapped[Optional[str]] = mapped_column(ForeignKey('factions.id'))
    parent_id: Mapped[Optional[str]] = mapped_column(ForeignKey('units.id'))

    faction: Mapped[Optional["Faction"]] = relationship(back_populates="units")
    parent: Mapped[Optional["Unit"]] = relationship(remote_side=[id], back_populates="attachments")
    attachments: Mapped[List["Unit"]] = relationship(back_populates="parent") 
    keywords: Mapped[List["Keyword"]] = relationship(back_populates="unit") 
    stats: Mapped[List["StatProfile"]] = relationship(back_populates="unit")
    abilities: Mapped[List["Ability"]] = relationship(back_populates="unit")  
    constraints: Mapped[List["Constraint"]] = relationship(back_populates="unit") 
    costs: Mapped[List["Cost"]] = relationship(back_populates="unit")  
    rules: Mapped[List["RuleLink"]] = relationship(back_populates="unit") 

    keyword_names = association_proxy('keywords', 'name')