"""Minimal Telegram bot entry point. Run with: python bot.py"""
import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo, Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
WEBAPP_URL = os.environ.get("WEBAPP_URL", "https://example.com/webapp/")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🎴 شروع بازی حکم", web_app=WebAppInfo(url=WEBAPP_URL))]]
    await update.message.reply_text(
        "به HOKM CLUB خوش آمدی!\nبرای شروع بازی روی دکمه زیر بزن.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

def main():
    if not TOKEN:
        raise RuntimeError("Set BOT_TOKEN environment variable first.")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
