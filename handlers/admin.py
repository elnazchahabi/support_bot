from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import MessageHandler, CommandHandler, filters, ContextTypes
from config import ADMIN_ID

QUICK_REPLIES = [
    "✅ درخواست شما ثبت شد. در حال بررسی هستیم.",
    "📦 سفارش شما در حال پردازش است.",
    "💳 لطفاً رسید پرداخت را ارسال کنید.",
    "🤖 لطفاً مشکل فنی را دقیق‌تر شرح دهید.",
]

async def admin_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.chat_id != ADMIN_ID:
        return
    if not update.message.reply_to_message:
        return

    lines = update.message.reply_to_message.text.splitlines()
    user_line = [line for line in lines if "ID:" in line]
    if not user_line:
        return

    user_id = int(user_line[0].split("ID:")[1].strip())
    await context.bot.send_message(chat_id=user_id, text=f"📬 پاسخ ادمین:\n\n{update.message.text}")

admin_reply_handler = MessageHandler(filters.TEXT & filters.REPLY, admin_reply)

async def quick_replies(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.chat_id != ADMIN_ID:
        return

    text = "\n".join([f"{i+1}. {msg}" for i, msg in enumerate(QUICK_REPLIES)])
    await update.message.reply_text(f"📌 پاسخ‌های آماده:\n\n{text}\n\nبرای ارسال، یکی رو کپی کرده و ریپلای کن.")

quick_replies_handler = CommandHandler("quickreplies", quick_replies)
