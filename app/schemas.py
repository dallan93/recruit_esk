from pydantic import BaseModel
from datetime import date

class UserCreate(BaseModel):
    name: str
    role: str
    start_date: date


class UserResponse(BaseModel):
    id: int
    name: str
    role: str
    start_date: date


    class Config:
        orm_mode = True