import os
from datetime import timedelta
from dotenv import load_dotenv
from passlib.context import CryptContext
from jose import jwt

load_dotenv()

# JWT configuration. There is no default on purpose: a key that is public in the
# source code would let anyone forge a login token.
JWT_SECRET = os.getenv("JWT_SECRET", "")
if len(JWT_SECRET) < 32:
    raise RuntimeError(
        "JWT_SECRET is missing or shorter than 32 characters. Generate one with: "
        'python -c "import secrets; print(secrets.token_urlsafe(48))" '
        "and set it in backend/.env"
    )
ALGORITHM = "HS256"

# Password hashing context
# Using bcrypt - passlib handles version compatibility automatically
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    """Generate bcrypt hash of password"""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify if password matches the hash"""
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict, expires_delta: timedelta = timedelta(hours=24)):
    """
    Create a JWT token.
    Default expiration is 24 hours (more secure for web applications).
    """
    from datetime import datetime
    to_encode = data.copy()
    expire = datetime.utcnow() + expires_delta
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, JWT_SECRET, algorithm=ALGORITHM)
