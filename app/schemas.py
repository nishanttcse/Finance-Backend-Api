from pydantic import BaseModel, Field, EmailStr
from datetime import date
from typing import Optional

# ------------------ USER ------------------

class UserCreate(BaseModel):
    name: str = Field(min_length=2)
    email: EmailStr
    password: str = Field(min_length=6)
    role: str

# ------------------ AUTH ------------------

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str

# ------------------ RECORD ------------------

class RecordCreate(BaseModel):
    amount: float = Field(gt=0)
    type: str  # income / expense
    category: str
    date: date
    notes: Optional[str] = None

# Optional: Response schema (VERY GOOD IMPRESSION 🔥)

class RecordResponse(BaseModel):
    id: int
    amount: float
    type: str
    category: str
    date: date
    notes: Optional[str]

    class Config:
        from_attributes = True