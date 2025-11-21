from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey

class Keyword(Base):
    __tablename__ = 'keywords'

    id: Mapped[int] = mapped_column(primary_key=True)
    unit_id: Mapped[str] = mapped_column(ForeignKey('units.id'))
    name: Mapped[str] = mapped_column()
    primary: Mapped[bool] = mapped_column(default=False)

    unit: Mapped["Unit"] = relationship(back_populates="keywords")