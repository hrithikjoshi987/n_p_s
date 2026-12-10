import random
import string
from passlib.context import CryptContext
import jwt
from datetime import datetime, timedelta, timezone
from app.core.config import settings
import os


# JWT Configuration (Security keys)
SECRET_KEY = settings.SECRET_KEY
# SECRET_KEY = "super_secret_proxy_key_change_this_later"
ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES # Token 1 ghante tak valid rahega

SQL_DATABASE_URL = settings.SQL_DATABASE_URL

# bcrypt algorithem use kiya hai has genrate karne ke liye
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_has(password: str):
    return pwd_context.hash(password)


def generate_10_char_id():
    # 10 character ka random alphanumeric string banayega
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict):
    to_encode = data.copy()
    expiry = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expiry})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt



