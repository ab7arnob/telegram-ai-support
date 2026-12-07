
import os
import requests
from flask import Flask, request, jsonify

TOKEN = os.getenv("BOT_TOKEN")
SECRET = os.getenv("WEBHOOK_SECRET", "miracle_support_secret_2026")
API = f"https://api.telegram.org/bot{TOKEN}"

app = Flask(__name__)

def send_message(chat_id, text, keyboard=None):
    data = {
        "chat_id": chat_id,
        "text": text,
        "reply_markup": keyboard
    }
    requests.post(f"{API}/sendMessage", json=data, timeout=20)

def menu():
    return {
        "keyboard": [
            [{"text": "💎 Diamond Top-Up"}],
            [{"text": "📦 Package List"}, {"text": "💳 Payment"}],
            [{"text": "👨‍💻 Customer Support"}]
        ],
        "resize_keyboard": True
    }

def packages():
    return {
        "keyboard": [
            [{"text": "Normal Top-Up"}],
            [{"text": "Weekly"}, {"text": "Weekly Lite"}],
            [{"text": "Monthly"}, {"text": "Level Up Pass"}],
            [{"text": "⬅️ Back to Menu"}]
        ],
        "resize_keyboard": True
    }

def reply(chat_id, message):
    msg = message.lower().strip()

    if msg in ["/start", "start", "hi", "hello", "হাই", "হ্যালো"]:
        send_message(
            chat_id,
            "👋 Welcome to Miracle AI Support!\n\n"
            "আপনাকে স্বাগতম। আমি আপনাকে Diamond Top-Up "
            "এবং অন্যান্য সার্ভিস সম্পর্কে সাহায্য করতে পারব।\n\n"
            "নিচের মেনু থেকে আপনার প্রয়োজনীয় সার্ভিস নির্বাচন করুন।",
            menu()
        )

    elif "diamond top-up" in msg or "ডায়মন্ড" in msg or "ডাইমন্ড" in msg:
        send_message(
            chat_id,
            "💎 কোন ধরনের Diamond Top-Up করতে চান?\n\n"
            "আপনার পছন্দের প্যাকেজটি নির্বাচন করুন:",
            packages()
        )

    elif msg in [
        "normal top-up", "weekly", "weekly lite",
        "monthly", "level up pass"
    ]:
        send_message(
            chat_id,
            f"💎 আপনার নির্বাচিত প্যাকেজ: {message}\n\n"
            "আপনার Game UID এবং Server ID পাঠান।\n"
            "আমাদের সাপোর্ট টিম অর্ডারের পরবর্তী ধাপ জানাবে।"
        )

    elif "package list" in msg or "প্যাকেজ" in msg or "price" in msg:
        send_message(
            chat_id,
            "📦 আমাদের Diamond Top-Up প্যাকেজসমূহ:\n\n"
            "💎 Normal Top-Up\n"
            "📅 Weekly\n"
            "📅 Weekly Lite\n"
            "📅 Monthly\n"
            "⭐ Level Up Pass\n\n"
            "প্যাকেজ নির্বাচন করতে Diamond Top-Up বাটনে চাপ দিন।",
            menu()
        )

    elif "payment" in msg or "পেমেন্ট" in msg or "বিকাশ" in msg:
        send_message(
            chat_id,
            "💳 Payment Support\n\n"
            "পেমেন্ট সংক্রান্ত তথ্য জানতে Customer Support "
            "বাটনে চাপ দিন।"
        )

    elif "customer support" in msg or "support" in msg or "সাপোর্ট" in msg:
        send_message(
            chat_id,
            "👨‍💻 Customer Support\n\n"
            "আপনার সমস্যাটি বিস্তারিত লিখে পাঠান।\n"
            "আমাদের সাপোর্ট টিম আপনাকে সাহায্য করবে।"
        )

    elif "⬅️ back to menu" in msg or "menu" in msg:
        send_message(chat_id, "🏠 Main Menu", menu())

    else:
        send_message(
            chat_id,
            "😊 আপনার মেসেজটি পেয়েছি!\n\n"
            "আপনাকে সঠিকভাবে সাহায্য করতে নিচের মেনু থেকে "
            "আপনার প্রয়োজনীয় বিষয়টি নির্বাচন করুন।",
            menu()
        )

@app.route("/", methods=["GET"])
def home():
    return "Miracle AI Support Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    if request.headers.get("X-Telegram-Bot-Api-Secret-Token") != SECRET:
        return "Unauthorized", 403

    update = request.get_json(silent=True) or {}
    message = update.get("message", {})
    chat = message.get("chat", {})
    text = message.get("text")

    if chat.get("id") and text:
        reply(chat["id"], text)

    return jsonify({"ok": True})

if __name__ == "__main__":
    if not TOKEN:
        raise ValueError("BOT_TOKEN is missing!")

    base_url = os.getenv("RENDER_EXTERNAL_URL")

    if base_url:
        result = requests.post(
            f"{API}/setWebhook",
            json={
                "url": base_url.rstrip("/") + "/webhook",
                "secret_token": SECRET
            },
            timeout=20
        )
        print("Webhook:", result.text)

    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 10000)))
