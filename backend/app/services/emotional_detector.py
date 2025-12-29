from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from transformers import pipeline
from sqlalchemy.orm import Session
from app.models.mood_log import MoodLog
from datetime import datetime, timedelta
import uuid

# 1. Initialize VADER (Fast, Rule-based, Good for Compound Score)
analyzer = SentimentIntensityAnalyzer()

# 2. Initialize Hugging Face Emotion Model (Deep Learning, Specific Emotions)
# We use a pipeline which handles tokenization automatically.
# Warning: This downloads the model (~400MB) on first use.
# Using 'top_k=None' to get all scores if needed, but here we'll just take top 1.
try:
    print("Loading Emotion Classification Model (this may take a moment)...")
    emotion_classifier = pipeline(
        "text-classification", 
        model="SamLowe/roberta-base-go_emotions", 
        top_k=None
    )
    print("Emotion Model Loaded.")
except Exception as e:
    print(f"Warning: Could not load Emotion Model: {e}")
    emotion_classifier = None

def analyze_text_sentiment(text: str) -> dict:
    """
    Analyzes text using both VADER (for stats) and Transformers (for labels).
    """
    # VADER Analysis
    scores = analyzer.polarity_scores(text)
    
    # Transformers Analysis
    primary_emotion = "Neutral" # Default fallbacks
    
    if emotion_classifier:
        try:
            results = emotion_classifier(text)
            # Results is list of lists: [[{'label': 'joy', 'score': 0.9}, ...]]
            if results and len(results) > 0:
                # Get the highest scoring label
                top_emotion = max(results[0], key=lambda x: x['score'])
                primary_emotion = top_emotion['label'] # e.g., 'admiration', 'sadness'
        except Exception as e:
            print(f"Error in emotion classification: {e}")
            # Fallback to VADER primitive mapping
            if scores['compound'] >= 0.05:
                primary_emotion = "Positive"
            elif scores['compound'] <= -0.05:
                primary_emotion = "Negative"
    else:
        # Fallback if model failed to load
        if scores['compound'] >= 0.05:
            primary_emotion = "Positive"
        elif scores['compound'] <= -0.05:
            primary_emotion = "Negative"

    return {
        "compound": scores['compound'],
        "pos": scores['pos'],
        "neu": scores['neu'],
        "neg": scores['neg'],
        "primary_emotion": primary_emotion
    }

def log_mood(user_id: str, text: str, db: Session) -> MoodLog:
    """
    Analyzes text, logs the mood to the database, and returns the log entry.
    """
    analysis = analyze_text_sentiment(text)
    
    new_log = MoodLog(
        log_id=str(uuid.uuid4()),
        user_id=user_id,
        sentiment_score=analysis['compound'],
        primary_emotion=analysis['primary_emotion'], # Now uses rich labels like "Optimism"
        timestamp=datetime.utcnow()
    )
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    return new_log

def get_moving_average(user_id: str, db: Session, days: int = 7) -> float:
    """
    Calculates the moving average of sentiment scores for the last N days.
    Returns 0.0 if no logs found.
    """
    cutoff_date = datetime.utcnow() - timedelta(days=days)
    logs = db.query(MoodLog).filter(
        MoodLog.user_id == user_id,
        MoodLog.timestamp >= cutoff_date
    ).all()
    
    if not logs:
        return 0.0
    
    total_score = sum(log.sentiment_score for log in logs)
    return total_score / len(logs)
