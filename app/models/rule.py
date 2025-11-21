from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Text

class Rule(Base):
    __tablename__ = 'rules'
    
    id: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[Optional[str]] = mapped_column()
    description: Mapped[Optional[str]] = mapped_column(Text)