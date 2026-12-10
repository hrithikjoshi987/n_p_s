from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from app.db.database import get_db
from sqlalchemy.orm import Session
from app.models.user import User
from app.utils import verify_password, create_access_token

router = APIRouter(tags=["Authentication"])


@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # 1. find user in user database
    user = db.query(User).filter(User.email == form_data.username).first()

    # 2. check user is authenticated or passwrod is correct
    if not user or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credentials")

    # 3. genrate jwt toke from user id and Role
    access_token = create_access_token(
        data={"user_id" : user.id, "role": user.role}
    )

    # 4. return access_token to user
    return {"access_token": access_token, "token_type": "bearer"}

