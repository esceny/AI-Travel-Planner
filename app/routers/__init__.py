
#CENTRAL ROUTER
""""
What does this file do?
Think of each router as a separate department:
- home.py handles the homepage.
- trips.py handles trip-related endpoints.
- health.py checks whether the backend is running.
- __init__.py brings these departments together under one central router.
"""""



# Import FastAPI's router system.
from fastapi import APIRouter

# Import all the individual application routers.
from app.routers import home, trips, health

# Create one central router for the application.
api_router = APIRouter()

# Register the home router.
api_router.include_router(home.router)

# Register the trips router.
api_router.include_router(
    trips.router,
    prefix="/trips",
    tags=["Trips"]
)

# Register the health router.
api_router.include_router(
    health.router,
    prefix="/health",
    tags=["Health"]
)
