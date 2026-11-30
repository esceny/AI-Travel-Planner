
# Import the database connection function.
from app.database.connection import get_db_connection


# This function provides a database connection to FastAPI.
def get_db():

    # Open a new MySQL connection.
    connection = get_db_connection()

    try:
        # Give the connection to the API endpoint.
        yield connection

    finally:
        # Close the connection after the request finishes.
        connection.close()

"""""
Unlike return, yield allows FastAPI 
to use the connection first and then continue executing 
the function's cleanup code. That is how 
we ensure the connection gets closed even if the
endpoint encounters an error.
"""""