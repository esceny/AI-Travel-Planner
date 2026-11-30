
#backend health check

# Import APIRouter from FastAPI.
from fastapi import APIRouter

# Create a separate router for health-related endpoints.
router = APIRouter()


# Health check endpoint.
@router.get("/")
def health_check():

    # Return the current health status of our application.
    return {
        "status": "healthy",
        "message": "AI Travel Planner backend is running"
    }
