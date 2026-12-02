from fastapi import FastAPI
from sqlalchemy import text
from app.database import engine

app = FastAPI(title="Docker FastAPI Demo")


@app.get("/")
def home():
    return {"message": "FastAPI running inside Docker!"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/db-health")
def database_health():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {"database": "connected"}