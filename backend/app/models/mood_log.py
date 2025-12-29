from sqlalchemy import Column, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from app.db.base import Base

class MoodLog(Base):
    __tablename__ = "mood_logs"

    log_id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.user_id"))
    sentiment_score = Column(Float)
    primary_emotion = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", backref="mood_logs")
