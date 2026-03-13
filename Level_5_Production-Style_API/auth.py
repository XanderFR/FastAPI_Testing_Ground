# auth.py
from datetime import datetime, timedelta
from passlib.context import CryptContext
from jose import JWTError, jwt

# Secret key to sign JWT tokens (hall passes)
SECRET_KEY = "mysecretkey123"  # In real life, use a long random string!
ALGORITHM = "HS256"  # The type of JWT signing
ACCESS_TOKEN_EXPIRE_MINUTES = 30  # Token lasts 30 minutes

# PBKDF2 password hasher (works with any length)
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

def hash_password(password: str) -> str:
    """Scramble password safely"""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Check if password matches the scrambled version"""
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    """Make a hall pass (JWT) for the user"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt