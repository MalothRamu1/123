import os
import secrets  # Truly random library
from flask import Flask
from threading import Thread
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

app = Flask('')

@app.route('/')
def home():
    return "Genuine Bot is Live!"

def run():
    app.run(host='0.0.0.0', port=8080)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Genuine Generator Active! 🎰\nSend any period number to get a secure result.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    period = update.message.text
    if period.isdigit():
        # secrets.randbelow(10) picks 0-9 with no predictable pattern
        num = secrets.randbelow(10) 
        size = "Big (5-9)" if num >= 5 else "Small (0-4)"
        
        response = (
            f"✅ **Genuine Result**\n"
            f"━━━━━━━━━━━━━━\n"
            f"📅 Period: `{period}`\n"
            f"🎲 Number: `{num}`\n"
            f"📏 Size: `{size}`\n"
            f"━━━━━━━━━━━━━━\n"
            f"🛡️ *Cryptographically Secure*"
        )
        await update.message.reply_text(response, parse_mode='Markdown')
    else:
        await update.message.reply_text("Please enter digits only.")

if __name__ == '__main__':
    Thread(target=run).start()
    TOKEN = os.getenv("BOT_TOKEN")
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    application.run_polling()
    