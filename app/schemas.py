from pydantic import BaseModel

class UnitCategoryBase(BaseModel):
    id: str
    name: str


class UnitBase(BaseModel):
    id: int
    name: str
    category_id: str | None = None


    class Config:
        from_attributes = True