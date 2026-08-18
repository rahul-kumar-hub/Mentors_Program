from fastapi import FastAPI
from sqlalchemy import text

from app.database import engine
app = FastAPI()


@app.get("/")
def home():
    return {"message": "Mentor Platform API is running!"}


@app.get("/test-db")
def test_db():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))

    return {"database": result.scalar()}