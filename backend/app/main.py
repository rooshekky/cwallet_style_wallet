import os
import secrets
from fastapi import FastAPI, Depends, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select
from .db import init_db, get_session
from .models import User, Balance, Tx, TelegramLink
from .schemas import SignupIn, LoginIn, SendIn
from .auth import hash_password, verify_password, create_token, decode_token
from .wallets import create_eth_wallet

app = FastAPI(title="CWallet Style Starter")
FRONTEND_URL = os.getenv("FRONTEND_URL", "*")
BOT_USERNAME = os.getenv("TELEGRAM_BOT_USERNAME", "@yourwalletbot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL] if FRONTEND_URL != "*" else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    init_db()

def get_current_user(authorization: str = Header(default=""), session: Session = Depends(get_session)):
    if not authorization.startswith("Bearer "):
        raise HTTPException(401, "Missing bearer token")
    token = authorization.replace("Bearer ", "", 1)
    try:
        payload = decode_token(token)
        user_id = int(payload["sub"])
    except Exception:
        raise HTTPException(401, "Invalid token")
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(401, "User not found")
    return user

@app.get("/")
def root():
    return {"status": "wallet backend running"}

@app.post("/auth/signup")
def signup(data: SignupIn, session: Session = Depends(get_session)):
    exists = session.exec(select(User).where(User.email == data.email)).first()
    if exists:
        raise HTTPException(400, "Email already exists")
    wallet = create_eth_wallet()
    user = User(
        email=data.email,
        password_hash=hash_password(data.password),
        eth_address=wallet["address"],
        eth_private_key_encrypted=wallet["encrypted_private_key"],
        eth_mnemonic=wallet["mnemonic"],
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    session.add(Balance(user_id=user.id, symbol="BTC", amount=0.03))
    session.add(Balance(user_id=user.id, symbol="ETH", amount=1.42))
    session.add(Balance(user_id=user.id, symbol="USDT", amount=850.0))
    session.add(Tx(user_id=user.id, kind="received", symbol="USDT", amount=250, note="Starter bonus"))
    session.commit()
    return {"token": create_token(user.id)}

@app.post("/auth/login")
def login(data: LoginIn, session: Session = Depends(get_session)):
    user = session.exec(select(User).where(User.email == data.email)).first()
    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(401, "Invalid credentials")
    return {"token": create_token(user.id)}

@app.get("/me")
def me(user: User = Depends(get_current_user)):
    return {"id": user.id, "email": user.email, "telegram_username": user.telegram_username, "eth_address": user.eth_address}

@app.get("/wallet/balances")
def balances(user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    items = session.exec(select(Balance).where(Balance.user_id == user.id)).all()
    return {"assets": [{"symbol": x.symbol, "amount": x.amount} for x in items]}

@app.get("/wallet/txs")
def txs(user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    items = session.exec(select(Tx).where(Tx.user_id == user.id)).all()
    return {"transactions": [{"kind": x.kind, "symbol": x.symbol, "amount": x.amount, "note": x.note} for x in items]}

@app.post("/wallet/send")
def send(data: SendIn, user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    bal = session.exec(select(Balance).where(Balance.user_id == user.id, Balance.symbol == data.symbol)).first()
    if not bal:
        raise HTTPException(404, "Asset not found")
    if data.amount <= 0 or bal.amount < data.amount:
        raise HTTPException(400, "Insufficient balance")
    bal.amount -= data.amount
    session.add(bal)
    session.add(Tx(user_id=user.id, kind="sent", symbol=data.symbol, amount=data.amount, note=data.note or "Manual send"))
    session.commit()
    return {"ok": True, "remaining": bal.amount}

@app.post("/wallet/create-eth")
def create_eth(user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    if user.eth_address:
        return {"address": user.eth_address, "already_exists": True}
    wallet = create_eth_wallet()
    user.eth_address = wallet["address"]
    user.eth_private_key_encrypted = wallet["encrypted_private_key"]
    user.eth_mnemonic = wallet["mnemonic"]
    session.add(user)
    session.commit()
    return {"address": user.eth_address, "already_exists": False}

@app.post("/telegram/link-code")
def telegram_link_code(user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    code = secrets.token_hex(4)
    link = TelegramLink(code=code, user_id=user.id)
    user.telegram_code = code
    session.add(user)
    session.add(link)
    session.commit()
    return {"code": code, "bot": BOT_USERNAME, "deep_link": f"https://t.me/{BOT_USERNAME.replace('@', '')}?start={code}"}
