from fastapi import FastAPI
from app.routes import importer, categories
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(importer.router)
app.include_router(categories.router)