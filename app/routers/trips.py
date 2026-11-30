
# Import APIRouter to create a separate group of endpoints.
from fastapi import APIRouter

# Create a router for all trip-related operations.
router = APIRouter()


# Temporary test endpoint.
# This will help us check whether our trips router works.
@router.get("/")
def get_trips():

    return {
        "message": "Trips module is working!",
        "trips": []
    }
