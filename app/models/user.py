from sqlalchemy import Column, Integer, String, Date, Time, JSON, DateTime, Text
from sqlalchemy.sql import func
from app.database import Base
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

# SQLAlchemy User model
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    first_name = Column(String)
    last_name = Column(String)
    role_id = Column(Integer)
    birth_date = Column(Date, nullable=True)  # Allow null values for optional fields
    birth_time = Column(Time, nullable=True)  # Allow null values for optional fields
    location = Column(String, nullable=True)  # Allow null values for optional fields
    mbti_profile = Column(JSON, nullable=True)  # Optional profile fields
    numerology_profile = Column(JSON, nullable=True)
    astrology_profile = Column(JSON, nullable=True)
    iching_progress = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

# Pydantic schema for creating a user
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    first_name: str
    last_name: str

    class Config:
        from_attributes = True

# SQLAlchemy Contact model for the Contact form submissions
class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    subject = Column(String(200), nullable=False)
    message = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
