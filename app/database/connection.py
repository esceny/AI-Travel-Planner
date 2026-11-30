
# Import the MySQL connector library.
import mysql.connector

# Import dotenv to load environment variables from the .env file.
from dotenv import load_dotenv

# Import os to read environment variables.
import os

# Load the variables stored in the project's .env file.
load_dotenv()


# Function to establish a connection with MySQL.
def get_db_connection():

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", 3306)),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection
