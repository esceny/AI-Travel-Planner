
# Import FastAPI to create our application.
from fastapi import FastAPI

# Import application settings.
from app.config import APP_NAME, APP_VERSION, APP_DESCRIPTION

# Import our routers.
from app.routers import home, trips

# Create the main FastAPI application.
app = FastAPI(
    title=APP_NAME,
    description=APP_DESCRIPTION,
    version=APP_VERSION
)

# Connect the homepage router.
app.include_router(home.router)

# Connect the trips router.
app.include_router(trips.router, prefix="/trips", tags=["Trips"])
