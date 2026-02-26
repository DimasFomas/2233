import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.getenv("BOT_TOKEN")

# ВСТАВЬ ID ТРЁХ ЛЮДЕЙ
ADMIN_IDS = [
    5840802185,
    1176627790,
    1151014367
]

async def handle_all(update: Update, context: ContextTypes.DEFAULT_TYPE):

    # Пересылаем всё сообщение админам
    for admin_id in ADMIN_IDS:
        await context.bot.forward_message(
            chat_id=admin_id,
            from_chat_id=update.effective_chat.id,
            message_id=update.message.message_id
        )

    # Подтверждение отправителю
    await update.message.reply_text("Сообщение отправлено ✅")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Принимаем ВСЁ кроме команд
    app.add_handler(
        MessageHandler(
            filters.ALL & ~filters.COMMAND,
            handle_all
        )
    )

    print("Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()
