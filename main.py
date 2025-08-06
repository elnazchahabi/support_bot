import asyncio
import nest_asyncio
from telegram.ext import ApplicationBuilder

from handlers.start import start_handler
from handlers.ticket import ticket_handler
from handlers.faq import faq_handler
from handlers.admin import admin_reply_handler, quick_replies_handler
from config import BOT_TOKEN

async def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # ثبت هندلرها
    app.add_handler(start_handler)
    app.add_handler(ticket_handler)
    app.add_handler(faq_handler)
    app.add_handler(admin_reply_handler)
    app.add_handler(quick_replies_handler)

    print("ربات راه‌اندازی شد...")
    await app.run_polling()

if __name__ == "__main__":
    nest_asyncio.apply()
    asyncio.get_event_loop().run_until_complete(main())
