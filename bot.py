Перейти на версию для людей с ограниченными возможностями.
<Без темы>
Виталий Ефимов
Сегодня, 20:27
Кому:вам
import telebot
import requests
import json
import os

# ===== НАСТРОЙКИ (БЕРУТСЯ ИЗ ПЕРЕМЕННЫХ ОКРУЖЕНИЯ) =====
TOKEN = os.environ.get("TELEGRAM_TOKEN")
DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY")
# =======================================================

bot = telebot.TeleBot(TOKEN)

SYSTEM_PROMPT = """Ты — тёплый и внимательный собеседник. Твоя задача — помочь человеку выговориться.
Не давай медицинских советов, не ставь диагнозов. Слушай внимательно, задавай уточняющие вопросы.
Отражай эмоции собеседника. Если чувствуешь, что человеку нужна профессиональная помощь,
мягко предложи обратиться к психологу. В начале каждого разговора напоминай, что ты ИИ-помощник, а не психолог."""

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "👋 Привет! Я внимательный слушатель. Расскажи, что у тебя на душе.")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    bot.send_chat_action(message.chat.id, 'typing')
   
    user_message = message.text
   
    url = "https://api.deepseek.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message}
        ],
        "max_tokens": 500,
        "temperature": 0.7
    }
   
    try:
        response = requests.post(url, headers=headers, json=data)
        result = response.json()
        answer = result["choices"][0]["message"]["content"]
        bot.reply_to(message, answer)
    except Exception as e:
        bot.reply_to(message, "Извините, сейчас не могу ответить. Попробуйте позже.")

if __name__ == "__main__":
    print("Бот запущен!")
    bot.infinity_polling()

