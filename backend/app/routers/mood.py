from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.mood import MoodLogCreate, MoodLogResponse, MoodHistoryResponse
from app.services.emotional_detector import log_mood, get_moving_average

router = APIRouter()

@router.post("/log", response_model=MoodLogResponse)
def log_user_mood(mood_in: MoodLogCreate, db: Session = Depends(get_db)):
    # In real app, verify user_id exists
    log = log_mood(mood_in.user_id, mood_in.text, db)
    return log

@router.get("/history/{user_id}", response_model=MoodHistoryResponse)
def get_user_mood_history(user_id: str, db: Session = Depends(get_db)):
    avg = get_moving_average(user_id, db)
    return {"moving_average_7_days": avg}
