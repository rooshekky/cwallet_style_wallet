# CWallet-style wallet starter

This starter includes:
- CWallet-inspired dark dashboard UI
- Next.js frontend
- FastAPI backend
- JWT auth
- Demo balances and tx history
- Real ETH wallet generation using eth-account
- Telegram bot linking via deep link /start <code>

## Railway deploy

Best setup is 3 services:
1. backend -> root directory backend
2. frontend -> root directory frontend
3. telegram-bot -> root directory backend, custom start command: python -m app.telegram_bot

### Backend variables
PORT=8000
SECRET_KEY=replace-with-a-long-random-secret
APP_ENCRYPTION_SECRET=replace-with-another-long-random-secret
ACCESS_TOKEN_EXPIRE_MINUTES=10080
DATABASE_URL=sqlite:///./wallet.db
FRONTEND_URL=https://your-frontend-domain.up.railway.app
TELEGRAM_BOT_USERNAME=@yourwalletbot

### Frontend variables
PORT=3000
NEXT_PUBLIC_API_URL=https://your-backend-domain.up.railway.app

### Telegram bot variables
TELEGRAM_BOT_TOKEN=your-telegram-bot-token
DATABASE_URL=sqlite:///./wallet.db
TELEGRAM_BOT_USERNAME=@yourwalletbot
APP_ENCRYPTION_SECRET=replace-with-the-same-secret-used-on-backend
SECRET_KEY=replace-with-the-same-secret-used-on-backend
