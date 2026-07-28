"""
Main FastAPI application.
"""

from fastapi import FastAPI

from app.database import Base, engine
from app.routes import router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Ticket Classifier API",
    description="AI-powered backend API for automatic ticket classification and prioritization.",
    version="1.0.0"
)

app.include_router(router)


@app.get("/", tags=["Health"])
def health_check():
    """
    Health check endpoint.
    """
    return {
        "status": "success",
        "message": "Ticket Classifier API is running."
    }