from pydantic import BaseModel, EmailStr
from typing import Optional

class UserBase(BaseModel):
    email: EmailStr
    first_name: str
    last_name: str
    birth_date: Optional[str] = None  # Make optional
    birth_time: Optional[str] = None  # Make optional
    location: Optional[str] = None     # Make optional

class UserCreate(UserBase):
    password: str  # Password is required for registration

    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    birth_date: Optional[str] = None
    birth_time: Optional[str] = None
    location: Optional[str] = None

class User(UserBase):
    id: int

    class Config:
        orm_mode = True
