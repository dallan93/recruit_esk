from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import xml.etree.ElementTree as ET

from app.database import get_db
from app import models


router = APIRouter()


@router.post("/import/categories")
def import_unit_categories(db: Session = Depends(get_db)):
    tree = ET.parse("/home/dougallo/projects/recruit_esk/app/tau.xml")
    root = tree.getroot()

    categories = root.findall(".//categoryEntry")

    for c in categories:
        category = models.UnitCategory(
            id=c.attrib['id'],
            name=c.attrib['name']
        )
        db.merge(category)

    db.commit()
    return {"message": f"Imported {len(categories)} unit categories."}