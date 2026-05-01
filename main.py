import telebot
import requests

TOKEN = "YOUR_BOT_TOKEN"
bot = telebot.TeleBot(TOKEN)

def check_instagram(username):
    url = f"https://www.instagram.com/{username}/"
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        r = requests.get(url, headers=headers, timeout=10)

        if r.status_code == 200:
            return "🟢 LIVE ACCOUNT"
        elif r.status_code == 404:
            return "🔴 NOT FOUND"
        else:
            return "⚠️ UNKNOWN"

    except:
        return "⚠️ ERROR"

@bot.message_handler(commands=['start'])
def start(m):
    bot.send_message(m.chat.id, "Instagram username পাঠাও:")

@bot.message_handler(func=lambda m: True)
def handle(m):
    username = m.text.replace("@", "").strip()
    result = check_instagram(username)

    bot.send_message(m.chat.id, f"@{username}\n{result}")

bot.polling()
