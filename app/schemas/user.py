
# Import Pydantic tools for data validation.
from pydantic import BaseModel, EmailStr, Field


# Define the information required to register a new user.
class UserCreate(BaseModel):

    # User's full name must contain at least 2 characters.
    full_name: str = Field(min_length=2, max_length=100)

    # Validate that the email has a valid email format.
    email: EmailStr

    # Require a password of at least 8 characters.
    password: str = Field(min_length=8, max_length=128)

# Define the information returned after successful registration.
class UserResponse(BaseModel):

    # Unique ID assigned to the user by MySQL.
    id: int

    # User's full name.
    full_name: str

    # User's email address.
    email: EmailStr
