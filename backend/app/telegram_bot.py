import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from sqlmodel import Session, select
from .db import engine
from .models import TelegramLink, User

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.effective_message
    chat = update.effective_chat
    user = update.effective_user
    code = context.args[0] if context.args else None

    if not code:
        await message.reply_text("Send /start <code> to link your wallet.")
        return

    with Session(engine) as session:
        link = session.exec(select(TelegramLink).where(TelegramLink.code == code)).first()
        if not link:
            await message.reply_text("Invalid or expired link code.")
            return

        wallet_user = session.get(User, link.user_id)
        if not wallet_user:
            await message.reply_text("User not found.")
            return

        wallet_user.telegram_username = user.username or user.first_name
        wallet_user.telegram_chat_id = str(chat.id)
        wallet_user.telegram_code = None
        session.add(wallet_user)
        session.delete(link)
        session.commit()

    await message.reply_text("Telegram linked successfully. Return to the wallet app.")

def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("Missing TELEGRAM_BOT_TOKEN")
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
