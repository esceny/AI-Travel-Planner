
# Import the FastAPI class from the fastapi package.
from fastapi import FastAPI

# Create an instance of the FastAPI application.
# This object will manage our API routes and application settings.
app = FastAPI(
    title="AI Travel Planner",
    description="An intelligent travel planning application",
    version="1.0.0"
)


# GET is an HTTP method used to retrieve information.
# "/" represents the root URL of our application.
@app.get("/")
def home():
    # Return a Python dictionary.
    # FastAPI automatically converts it into a JSON response.
    return {
        "message": "Welcome to AI Travel Planner!",
        "status": "Application is running"
    }
