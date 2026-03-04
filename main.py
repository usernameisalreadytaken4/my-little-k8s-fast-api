from fastapi import FastAPI

from api import item_router
from database import engine
from models import Base


app = FastAPI()

app.include_router(item_router)


@app.get("/")
async def read_root():
    return {"message": "Hello Fast API"}
