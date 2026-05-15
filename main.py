from fastapi import FastAPI

from core.database import engine
from models.base import Base
import models

from routes.user_routes import router as user_routes

import utils.transport
import utils.session
app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(user_routes)

@app.get("/")
def home():
    return {"message": "Blog API Running"}