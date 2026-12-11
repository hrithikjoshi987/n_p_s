<<<<<<< HEAD
from pydantic import BaseModel, EmailStr, model_validator
from datetime import datetime
from typing import Optional
from enum import Enum

class UserRole(str, Enum):
    manager = "manager"
    developer = "developer"

class UserBase(BaseModel):
    name: str
    email: EmailStr
    role: UserRole
    manager_id: Optional[str] = None  # Integer se String kar diya

class UserCreate(UserBase):
    password: str

    @model_validator(mode='after')
    def validate_role_and_manager(self):
        # Agar Developer hai, toh kisi Manager ki 10-char ID compulsory hai
        if self.role == UserRole.developer and not self.manager_id:
            raise ValueError("Developer create karte waqt manager_id compulsory hai.")
        
        # Agar Manager ban raha hai, toh Master Admin (Tumhari ID) default assign hogi
        if self.role == UserRole.manager:
            self.manager_id = "HVJ_ADMIN" 
            
        return self

class UserResponse(UserBase):
    id: str  # Integer se String kar diya
    created_date_time: datetime

    class Config:
        from_attributes = True
=======
from pydantic import BaseModel, EmailStr, model_validator
from datetime import datetime
from typing import Optional
from enum import Enum

class UserRole(str, Enum):
    admin = "admin"
    manager = "manager"
    developer = "developer"

class UserBase(BaseModel):
    name: str
    email: EmailStr
    role: UserRole
    manager_id: Optional[str] = None 

class UserCreate(UserBase):
    password: str

    @model_validator(mode='after')
    def validate_role_and_manager(self):
        # Agar Developer hai, toh kisi Manager ki 10-char ID compulsory hai
        if self.role == UserRole.developer and not self.manager_id:
            raise ValueError("Developer create karte waqt manager_id compulsory hai.")
        
        # Agar Manager ban raha hai, toh Master Admin (Tumhari ID) default assign hogi
        if self.role == UserRole.manager:
            self.manager_id = "HVJ_ADMIN"
            
        return self

class UserResponse(UserBase):
    id: str  # Integer se String kar diya
    created_date_time: datetime

    class Config:
        from_attributes = True

class UserLogin(UserBase):
    email: EmailStr
    password: str


class UserLoginResponse(UserBase):
    name: str  # Integer se String kar diya
    logintime: datetime

    class Config:
        from_attributes = True

>>>>>>> 587f03a (add login function)
