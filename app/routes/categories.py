from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import models


router = APIRouter()

@router.post("/categories")

def list_categories(db: Session = Depends(get_db)):
    categories = db.query(models.UnitCategory).all()