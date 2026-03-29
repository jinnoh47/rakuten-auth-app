from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime, timezone

from database import Base


class User(Base):
    """
    users 테이블 정의.
    pandas로 치면: df.columns = ["id", "email", "hashed_password", "created_at"]
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))