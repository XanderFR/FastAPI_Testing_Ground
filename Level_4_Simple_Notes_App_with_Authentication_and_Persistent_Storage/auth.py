# auth.py
from passlib.context import CryptContext

# Simple password hashing using PBKDF2
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

def hash_password(password: str) -> str:
    """
    Turn a plain password into a hashed password safely.
    Works with any length of password.
    """
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Check if a plain password matches the hashed version.
    Returns True if it matches, False otherwise.
    """
    return pwd_context.verify(plain_password, hashed_password)