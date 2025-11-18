from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base


class UnitCategory(Base):
    __tablename__ = "unit_categories"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)

    units = relationship("Unit", back_populates="category")


class Unit(Base):
    __tablename__ = "units"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)

    category_id = Column(String, ForeignKey("unit_categories.id"))
    category = relationship("UnitCategory", back_populates="units")

