import google.generativeai as genai

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

BOT_TOKEN = "8849284248:AAFDepk__6fQ764c1BM0bs3aEWfZnBPjdRA"
GEMINI_API_KEY = "AQ.Ab8RN6IMXdKGHNCjx2UA71N3BVJK65FeSqqppY0A__ZwTOFDeA"

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-1.5-flash")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello. I am JAR AI.\n\nTalk to me in private chat."
    )


async def ai_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        user_message = update.message.text

        response = model.generate_content(user_message)

        await update.message.reply_text(
            response.text[:4000]
        )

    except Exception as e:
        await update.message.reply_text(
            f"Error: {e}"
        )


app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, ai_reply)
)

print("JAR AI is running...")
app.run_polling()
