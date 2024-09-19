from sqlalchemy import Column, Integer, String, Date, Time, JSON, DateTime, ForeignKey
from sqlalchemy.sql import func
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    first_name = Column(String)
    last_name = Column(String)
    role_id = Column(Integer, ForeignKey("roles.id"))
    birth_date = Column(Date)
    birth_time = Column(Time)
    location = Column(String)
    mbti_profile = Column(JSON)
    numerology_profile = Column(JSON)
    astrology_profile = Column(JSON)
    iching_progress = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
