
from fastapi import FastAPI

# Import application settings.
from app.config import APP_NAME, APP_VERSION, APP_DESCRIPTION

# Import the central router.
from app.routers import api_router

# Create the FastAPI application.
app = FastAPI(
    title=APP_NAME,
    description=APP_DESCRIPTION,
    version=APP_VERSION
)

# Register all application endpoints through one central router.
app.include_router(api_router)
