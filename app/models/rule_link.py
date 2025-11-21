from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey
from app.models import Base, Unit, Rule

class RuleLink(Base):
    __tablename__ = 'rule_links'

    id: Mapped[int] = mapped_column(primary_key=True)
    unit_id: Mapped[Optional[str]] = mapped_column(ForeignKey('units.id'))
    rule_id: Mapped[Optional[str]] = mapped_column(ForeignKey('rules.id'))

    unit: Mapped[Optional["Unit"]] = relationship(back_populates="rules")
    rule: Mapped[Optional["Rule"]] = relationship()