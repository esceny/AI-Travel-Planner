
# Import the database connection function.
from app.database.connection import get_db_connection


# Test whether Python can connect to MySQL.
def test_database_connection():

    connection = get_db_connection()

    # Check whether the connection was successful.
    assert connection.is_connected() is True

    print("MySQL database connected successfully!")

    # Always close the connection after testing.
    connection.close()
