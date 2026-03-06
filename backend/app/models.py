from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True)
    password_hash: str
    telegram_username: Optional[str] = None
    telegram_chat_id: Optional[str] = None
    telegram_code: Optional[str] = None
    eth_address: Optional[str] = None
    eth_private_key_encrypted: Optional[str] = None
    eth_mnemonic: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Balance(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(index=True)
    symbol: str = Field(index=True)
    amount: float = 0.0

class Tx(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(index=True)
    kind: str
    symbol: str
    amount: float
    note: str = ""

class TelegramLink(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    code: str = Field(index=True, unique=True)
    user_id: int = Field(index=True)
