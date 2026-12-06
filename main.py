
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import Base, engine
from app.routers import books


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create database tables when application starts
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Book Manager API",
    description="REST API for managing books",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(books.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Book Manager API",
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
