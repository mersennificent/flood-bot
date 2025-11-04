from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# === настройки ===
TOKEN = "8426317507:AAE0UhEgV39Dkct_FliRQgurwfHWhd_NgBc"
ADMIN_ID = 7360213286

WELCOME_TEXT = (
    "Добро пожаловать!\n\n"
    "Для подачи заявки на вступление во флуд, пожалуйста, заполните анкету:\n\n"
    "1) Роль\n"
    "2) Ознакомлен(а) с правилами\n"
)

REPLY_TEXT = (
    "✅ Сообщение доставлено администрации.\n"
    "Оно будет рассмотрено в ближайшее время — ожидайте ответа."
)

# === /start ===
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME_TEXT)

# === Приём заявок от пользователей ===
async def handle_user_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = update.message.text

    # Отвечаем пользователю
    await update.message.reply_text(REPLY_TEXT)

    # Пересылаем админу
    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"📩 Новая заявка:\n\nОт: @{user.username or user.first_name}\nID: {user.id}\n\n{text}"
    )

# === Ответ пользователю от администратора ===
async def answer_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.chat_id != ADMIN_ID:
        return  # только админ может пользоваться

    if len(context.args) < 2:
        await update.message.reply_text("⚠️ Использование: /otvet <ID> <текст>")
        return

    user_id = context.args[0]
    reply_text = " ".join(context.args[1:])

    try:
        await context.bot.send_message(chat_id=int(user_id), text=f"💬 Ответ администрации:\n{reply_text}")
        await update.message.reply_text("✅ Ответ отправлен пользователю.")
    except Exception as e:
        await update.message.reply_text(f"❌ Ошибка при отправке: {e}")

# === Запуск ===
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("otvet", answer_command))  # латиницей!
    app.add_handler(MessageHandler(filters.ALL & ~filters.Chat(ADMIN_ID), handle_user_message))

    print("✅ Бот запущен.")
    app.run_polling()

if __name__ == "__main__":
    main()
