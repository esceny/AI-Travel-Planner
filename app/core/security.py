
# Import the password hashing utility.
from pwdlib import PasswordHash

# Create a password hasher using the recommended Argon2 algorithm.
password_hash = PasswordHash.recommended()


# Convert a plain-text password into a secure hash.
def hash_password(password: str) -> str:
    return password_hash.hash(password)


# Check whether a password matches its stored hash.
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)
