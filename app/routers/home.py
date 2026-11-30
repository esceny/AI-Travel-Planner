
# Import APIRouter from FastAPI.
from fastapi import APIRouter

# Create the router object.
# This is what main.py will import.
router = APIRouter()


# Register the homepage endpoint with this router.
@router.get("/")
def home():

    # Return a JSON response.
    return {
        "message": "Welcome to AI Travel Planner!",
        "status": "Application is running"
    }
