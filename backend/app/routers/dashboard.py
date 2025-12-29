from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.db.session import get_db
from app.models.mood_log import MoodLog
from typing import List, Dict

router = APIRouter()

@router.get("/overview")
def get_dashboard_overview(db: Session = Depends(get_db)):
    """
    Returns aggregated stats: Total logs, Average Sentiment.
    """
    total_logs = db.query(MoodLog).count()
    avg_sentiment = db.query(func.avg(MoodLog.sentiment_score)).scalar() or 0.0
    
    # Mood distribution
    sentiment_dist = db.query(
        MoodLog.primary_emotion, func.count(MoodLog.primary_emotion)
    ).group_by(MoodLog.primary_emotion).all()
    
    return {
        "total_logs": total_logs,
        "average_sentiment": avg_sentiment,
        "distribution": {emotion: count for emotion, count in sentiment_dist}
    }
