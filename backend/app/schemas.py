from typing import Optional
from pydantic import BaseModel, EmailStr

class SignupIn(BaseModel):
    email: EmailStr
    password: str

class LoginIn(BaseModel):
    email: EmailStr
    password: str

class SendIn(BaseModel):
    symbol: str
    amount: float
    note: Optional[str] = ""

class TelegramStartIn(BaseModel):
    code: str
    username: Optional[str] = None
    chat_id: Optional[str] = None
