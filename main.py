
import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["💎 Diamond Top-Up"],
        ["📦 Package List", "💳 Payment"],
        ["👨‍💻 Customer Support"]
    ]

    await update.message.reply_text(
        "আসসালামু আলাইকুম! 😊\n\n"
        "Miracle AI Support-এ স্বাগতম!\n"
        "আপনাকে কীভাবে সাহায্য করতে পারি?",
        reply_markup=ReplyKeyboardMarkup(
            keyboard, resize_keyboard=True
        )
    )

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message.text.lower()

    if "diamond" in message or "টপআপ" in message:
        await update.message.reply_text(
            "💎 আপনি কোন প্যাকেজ নিতে চান?\n\n"
            "1. Normal Top-Up\n"
            "2. Weekly\n"
            "3. Weekly Lite\n"
            "4. Monthly\n"
            "5. Level Up Pass\n\n"
            "আপনার পছন্দের প্যাকেজটি লিখুন।"
        )

    elif "weekly" in message or "normal" in message:
        await update.message.reply_text(
            "চমৎকার! 😊\n"
            "আপনি কোন প্যাকেজটি নিতে চান তা নিশ্চিত করুন।"
        )

    elif "payment" in message or "পেমেন্ট" in message:
        await update.message.reply_text(
            "💳 পেমেন্ট সংক্রান্ত তথ্যের জন্য "
            "অ্যাডমিনের সঙ্গে যোগাযোগ করুন।"
        )

    else:
        await update.message.reply_text(
            "আপনার মেসেজটি পেয়েছি। 😊\n"
            "আপনাকে সাহায্য করার চেষ্টা করছি।"
        )

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN is missing")

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, reply)
    )

    app.run_polling()

if __name__ == "__main__":
    main()
