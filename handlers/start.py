from telegram import Update
from telegram.ext import CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    full_name = update.effective_user.full_name
    username = update.effective_user.username

    # پرینت در ترمینال
    print(f"📌 کاربر جدید: {full_name} (@{username}) - ID: {user_id}")

    await update.message.reply_text(
        f"سلام {full_name}!\nآیدی عددی شما: `{user_id}`\nبرای ثبت تیکت /ticket رو بزنید.",
        parse_mode="Markdown"
    )

start_handler = CommandHandler("start", start)
