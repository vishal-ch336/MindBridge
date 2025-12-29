from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.crisis_detector import check_crisis_risk
from app.services.emotional_detector import log_mood
from app.services.llm_service import generate_response

router = APIRouter()

@router.post("/message", response_model=ChatResponse)
def chat_message(request: ChatRequest, db: Session = Depends(get_db)):
    # 1. Check Crisis (Module 3)
    is_risk, safety_response = check_crisis_risk(request.message)
    if is_risk:
        # Log event (omitted for brevity, assume logged via mood or separate crisis log)
        return ChatResponse(response=safety_response, is_crisis=True)
    
    # 2. Log Mood (Module 1)
    # This also helps track "Emotional Decline"
    log_mood(request.user_id, request.message, db)
    
    # 3. Generate Response (Module 2)
    # TODO: Integrate RAG here (Module 2 Memory)
    
    # Construct history for LLM
    history = [m.model_dump() for m in request.history]
    history.append({"role": "user", "content": request.message})
    
    response_text = generate_response(history)
    
    return ChatResponse(response=response_text, is_crisis=False)
