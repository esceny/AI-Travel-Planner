
from fastapi import APIRouter

# Create a router for trip-related endpoints.
router = APIRouter()


# Retrieve all trips.
@router.get("/")
def get_trips():

    return {
        "message": "Trips module is working!",
        "trips": []
    }
