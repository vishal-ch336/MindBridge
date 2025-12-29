from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse
import uuid

router = APIRouter()

@router.post("/signup", response_model=UserResponse)
def signup(user_in: UserCreate, db: Session = Depends(get_db)):
    # Check if user exists
    user = db.query(User).filter(User.alias == user_in.alias).first()
    if user:
        raise HTTPException(status_code=400, detail="Alias already taken")
    
    new_user = User(
        alias=user_in.alias,
        # Generate some default college_id or leave null
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post("/login", response_model=UserResponse)
def login(user_in: UserCreate, db: Session = Depends(get_db)):
    # Simple login (just check alias existence for this prototype)
    user = db.query(User).filter(User.alias == user_in.alias).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
