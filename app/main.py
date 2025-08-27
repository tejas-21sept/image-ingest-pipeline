# app/main.py

from fastapi import FastAPI
from .config import settings
from .schemas import HealthCheck

# --- Application Initialization ---
# Instantiate the FastAPI application, using the project name from settings.
app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)


# --- API Endpoints ---
@app.get("/", response_model=HealthCheck, tags=["Status"])
async def health_check():
    """
    Health Check Endpoint.

    This endpoint can be used to verify that the API is running and responsive.
    It provides a simple, consistent response confirming the service status.
    """
    return {"name": settings.PROJECT_NAME, "status": "ok"}