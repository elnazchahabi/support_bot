from telegram import Update
from telegram.ext import CommandHandler, ContextTypes

FAQ_LIST = [
    "❓ چطور سفارش ثبت کنم؟\n✅ از سایت یا با پیام به پشتیبانی",
    "❓ زمان پاسخگویی چقدره؟\n✅ حداکثر ۲۴ ساعت",
]

async def faq(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "\n\n".join(FAQ_LIST)
    await update.message.reply_text(f"📌 سوالات متداول:\n\n{text}")

faq_handler = CommandHandler("faq", faq)
