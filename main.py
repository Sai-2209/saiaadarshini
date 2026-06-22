from fastapi import FastAPI

from app.database.database import engine
from app.models.student import Student

from app.routes.auth import router as auth_router

Student.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router)

@app.get("/")
def home():
    return {
        "message": "CampusGenie AI Running"
    }