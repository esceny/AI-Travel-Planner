
from fastapi import APIRouter, Depends
from mysql.connector import MySQLConnection

from app.database.dependencies import get_db

# Create the users router.
router = APIRouter()


# Retrieve all users from the database.
@router.get("/")
def get_users(db: MySQLConnection = Depends(get_db)):

    # Create a cursor to execute SQL queries.
    cursor = db.cursor(dictionary=True)

    try:
        # Fetch user details from MySQL.
        cursor.execute(
            "SELECT id, full_name, email, created_at FROM users"
        )

        # Store all retrieved users.
        users = cursor.fetchall()

        return {
            "total_users": len(users),
            "users": users
        }

    finally:
        # Close the cursor after the query.
        cursor.close()
