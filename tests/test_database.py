
# Import FastAPI's dependency function.
from app.database.dependencies import get_db


# Test whether the database dependency provides a working connection.
def test_database_dependency():

    # Get the database connection from the generator.
    db = get_db()

    # Start the generator and receive the connection.
    connection = next(db)

    # Check that the connection is active.
    assert connection.is_connected() is True

    # Finish the generator, which triggers the finally block.
    try:
        next(db)
    except StopIteration:
        pass

    # Check that the connection has been closed.
    assert connection.is_connected() is False
