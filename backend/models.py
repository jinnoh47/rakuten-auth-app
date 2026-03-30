from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime, timezone

from database import Base


class User(Base):
    __tablename__ = "users" # table name is users by default

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False) # make it unique no duplicate email
    hashed_password = Column(String, nullable=False) # storing hashed password
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))