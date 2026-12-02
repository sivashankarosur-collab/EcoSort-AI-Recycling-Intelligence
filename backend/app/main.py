
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.database.connection import engine, Base
from app.models import entities

from app.api.materials import router as materials_router
from app.api.waste import router as waste_router
from app.api.ai import router as ai_router
from app.api.facilities import router as facilities_router
from app.api.recycling import router as recycling_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="EcoSort AI",
    description=(
        "AI-Powered Waste Classification, "
        "Recycling Intelligence and Resource Recovery Platform"
    ),
    version="1.0.0"
)

# Local frontend URLs plus the deployed Vercel URL.
frontend_urls = os.getenv("FRONTEND_URL", "")
allowed_origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

allowed_origins.extend(
    origin.strip()
    for origin in frontend_urls.split(",")
    if origin.strip()
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(materials_router, tags=["Materials"])
app.include_router(waste_router, tags=["Waste Management"])
app.include_router(ai_router, tags=["AI Classification"])
app.include_router(facilities_router, tags=["Facilities"])
app.include_router(recycling_router, tags=["Recycling Requests"])


@app.get("/", tags=["System"])
def home():
    return {
        "message": "Welcome to EcoSort AI!",
        "status": "Running Successfully",
        "version": "1.0.0"
    }


@app.get("/health", tags=["System"])
def health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception:
        return {
            "status": "unhealthy",
            "database": "disconnected"
        }
