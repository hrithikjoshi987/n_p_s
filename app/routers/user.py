<<<<<<< HEAD
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.user import User
from app.schemas.user import UserResponse, UserCreate
from app.utils import get_password_has
from datetime import datetime

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/", response_model=UserResponse)
def create_user(user_create_obj: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user_create_obj.email).first()

    print("\n\n")
    print(user_create_obj.password)
    print("\n\n")
    
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")


    password_hash = get_password_has(user_create_obj.password)

    new_user = User(
        name=user_create_obj.name,
        email=user_create_obj.email,
        role=user_create_obj.role,
        manager_id=user_create_obj.manager_id,
        password_hash=password_hash,
        created_date_time=datetime.now()
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

=======
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.user import User
from app.schemas.user import UserResponse, UserCreate, UserLogin, UserLoginResponse
from app.utils import get_password_has
from datetime import datetime

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/", response_model=UserResponse)
def create_user(user_create_obj: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user_create_obj.email).first()

    print("\n\n")
    print(user_create_obj.password)
    print("\n\n")
    
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")


    password_hash = get_password_has(user_create_obj.password)

    new_user = User(
        name=user_create_obj.name,
        email=user_create_obj.email,
        role=user_create_obj.role,
        manager_id=user_create_obj.manager_id,
        password_hash=password_hash,
        created_date_time=datetime.now()
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.get("/login", response_model=UserLoginResponse)
def login_user(user_login_obj: UserLogin, db: Session = Depends(get_db)):
    pass





>>>>>>> 587f03a (add login function)
