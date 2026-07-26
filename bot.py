from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

TOKEN = "8898754200:AAHc25qWdUcH6PsfQZ8EfjdFAshpuszLWeg"

queue = []
message_id = None
chat_id = None

def keyboard():
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("📝 سجل اسمك", callback_data="join")]
        ]
    )

def build_text():
    text = "📖 قائمة دور القراءة\n\n"

    if len(queue) == 0:
        text += "لا يوجد أحد مسجل.\n"
    else:
        for i, user in enumerate(queue, start=1):
            text += f"{i}. {user}\n"

    return text

async def newlist(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global message_id, chat_id, queue

    queue.clear()
    chat_id = update.effective_chat.id

    msg = await update.message.reply_text(
        build_text(),
        reply_markup=keyboard()
    )

    message_id = msg.message_id


async def join(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global queue

    query = update.callback_query
    await query.answer()

    user = query.from_user.full_name

    if user in queue:
        await query.answer("أنت مسجل بالفعل ✅", show_alert=True)
        return

    queue.append(user)

    await context.bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=build_text(),
        reply_markup=keyboard()
    )

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("newlist", newlist))
    app.add_handler(CallbackQueryHandler(join, pattern="join"))

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()