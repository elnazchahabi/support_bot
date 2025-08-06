from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import CommandHandler, MessageHandler, filters, ContextTypes, ConversationHandler
from config import ADMIN_ID
from services.ticket_service import save_ticket

CATEGORY, MESSAGE = range(2)

CATEGORIES = ["سفارش", "پرداخت", "فنی", "سایر"]
category_keyboard = ReplyKeyboardMarkup(
    [[KeyboardButton(cat)] for cat in CATEGORIES],
    resize_keyboard=True,
    one_time_keyboard=True
)

async def ticket_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("لطفاً دسته‌بندی مشکل را انتخاب کنید:", reply_markup=category_keyboard)
    return CATEGORY

async def ticket_category(update: Update, context: ContextTypes.DEFAULT_TYPE):
    category = update.message.text
    if category not in CATEGORIES:
        await update.message.reply_text("لطفاً یکی از گزینه‌ها را انتخاب کنید.")
        return CATEGORY

    context.user_data["category"] = category
    await update.message.reply_text("✅ دسته انتخاب شد.\nحالا لطفاً شرح مشکل را بنویسید:")
    return MESSAGE

async def ticket_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = update.message.text
    category = context.user_data["category"]

    ticket_id = save_ticket(user.id, text, category)

    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"📩 تیکت جدید:\nاز: {user.full_name} (@{user.username})\nID: {ticket_id}\nدسته: {category}\n\n{text}"
    )
    await update.message.reply_text("✅ تیکت شما با موفقیت ثبت شد.\n🕓 پشتیبانی به زودی پیگیری خواهد کرد.")
    return ConversationHandler.END

ticket_handler = ConversationHandler(
    entry_points=[CommandHandler("ticket", ticket_start)],
    states={
        CATEGORY: [MessageHandler(filters.TEXT & (~filters.COMMAND), ticket_category)],
        MESSAGE: [MessageHandler(filters.TEXT & (~filters.COMMAND), ticket_message)],
    },
    fallbacks=[],
)
