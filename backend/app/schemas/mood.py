from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class MoodLogCreate(BaseModel):
    text: str
    user_id: str # Ideally this comes from token, but for now explicit

class MoodLogResponse(BaseModel):
    log_id: str
    user_id: str
    sentiment_score: float
    primary_emotion: str
    timestamp: datetime

    class Config:
        from_attributes = True

class MoodHistoryResponse(BaseModel):
    moving_average_7_days: float
