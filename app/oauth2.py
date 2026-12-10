from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
import jwt
from app.core.config import settings


# This line tell Swager UI where to get token from
oauth2_schema = OAuth2PasswordBearer(tokenUrl = "login")

# This is our security guard function
def get_current_user(token: str = Depends(oauth2_schema)):

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        # Open the token (Decode) and get UserId and role from it
        payeload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])

        user_id:str = payeload.get("user_id")
        role:str = payeload.get("role")

        if user_id is None:
            raise credentials_exception

        return {"user_id": user_id, "role": role}
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token is expired, Need to Login")
    except jwt.PyJWKError:
        raise credentials_exception








