from fastapi import FastAPI

from app.database import engine
from app.models import Base
from app.routes.parking import router as parking_router
from app.routes.slots import router as slots_router

app = FastAPI(title="Smart Parking API")

#Creating tables on startup

Base.metadata.create_all(bind=engine)

app.include_router(parking_router)
app.include_router(slots_router)