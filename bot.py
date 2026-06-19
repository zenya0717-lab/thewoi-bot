import os

from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
from openai import OpenAI

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ALLOWED_TOPIC_ID = 68

    if update.effective_message.message_thread_id != ALLOWED_TOPIC_ID:
        return
   
    user_text = update.message.text

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {"role": "system", "content": "Ты полезный помощник. Отвечай на русском языке."},
            {"role": "user", "content": user_text}
        ]
    )

    answer = response.choices[0].message.content
    await update.message.reply_text(answer)

app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("OpenRouter bot started")

app.run_polling()