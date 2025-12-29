from pydantic import BaseModel
from typing import Optional

class UserBase(BaseModel):
    alias: str

class UserCreate(UserBase):
    pass

class UserResponse(UserBase):
    user_id: str
    college_id: Optional[str] = None

    class Config:
        from_attributes = True
