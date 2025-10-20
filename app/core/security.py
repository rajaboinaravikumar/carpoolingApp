from datetime import datetime, timedelta
from typing import Any, Union
from jose import jwt
from passlib.context import CryptContext
import redis
from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
redis_client = redis.from_url(settings.REDIS_URL)

def create_access_token(subject: Union[str, Any], expires_delta: timedelta = None) -> str:
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return encoded_jwt

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def store_otp(phone: str, otp: str) -> None:
    key = f"otp:{phone}"
    redis_client.setex(key, 600, otp)

def verify_otp(phone: str, otp: str) -> bool:
    key = f"otp:{phone}"
    stored_otp = redis_client.get(key)
    if stored_otp and stored_otp.decode('utf-8') == otp:
        redis_client.delete(key)
        return True
    return False