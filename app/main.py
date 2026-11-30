
from fastapi import FastAPI

# Import application settings.
from app.config import APP_NAME, APP_VERSION, APP_DESCRIPTION

# Import all application routers.
from app.routers import home, trips, health

# Create the FastAPI application.
app = FastAPI(
    title=APP_NAME,
    description=APP_DESCRIPTION,
    version=APP_VERSION
)

# Register application routers.
app.include_router(home.router)
app.include_router(trips.router, prefix="/trips", tags=["Trips"])
app.include_router(health.router, prefix="/health", tags=["Health"])
