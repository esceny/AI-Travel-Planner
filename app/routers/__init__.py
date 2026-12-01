
# CENTRAL ROUTER
#
# This file combines all application routers into one.
#
# home.py   -> Homepage
# trips.py  -> Trip-related endpoints
# health.py -> Backend health check
# users.py  -> User-related endpoints

from fastapi import APIRouter

# Import each router module explicitly.
import app.routers.home as home
import app.routers.trips as trips
import app.routers.health as health
import app.routers.users as users
import app.routers.auth as auth


# Create the central router.
api_router = APIRouter()


# Register the homepage router.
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

# Register the users router.
api_router.include_router(
    users.router,
    prefix="/users",
    tags=["Users"]
)
# Register the authentication router.
api_router.include_router(
    auth.router,
    prefix="/auth",
    tags=["Authentication"]
)