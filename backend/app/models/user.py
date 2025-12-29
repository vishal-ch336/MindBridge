from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.db.base import Base

class User(Base):
    __tablename__ = "users"

    user_id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    alias = Column(String, unique=True, index=True)
    college_id = Column(String, index=True, nullable=True)
    # hashed_password = Column(String) # If we add auth later
    # is_active = Column(Boolean, default=True)
