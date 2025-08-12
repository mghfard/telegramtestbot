from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters
import os
import json

# --- تنظیمات اولیه ---
# توکن ربات از بخش Secrets کلودفلر خوانده می‌شود
TOKEN = os.getenv("BOT_TOKEN")

# ساخت اپلیکیشن ربات
application = Application.builder().token(TOKEN).build()

# --- تعریف دستورات و پاسخ‌ها ---
async def start(update, context):
    """پاسخ به دستور /start"""
    await update.message.reply_text('سلام! هر پیامی بفرستید، من آن را تکرار می‌کنم.')

async def echo(update, context):
    """تکرار پیام کاربر"""
    await update.message.reply_text(update.message.text)

# --- ثبت دستورات در اپلیکیشن ---
application.add_handler(CommandHandler("start", start))
application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

# --- تابع اصلی که توسط کلودفلر ورکر فراخوانی می‌شود ---
async def main(request):
    """تابع اصلی ورودی برای پردازش آپدیت‌های تلگرام"""
    if request.method == "POST":
        # آپدیت تلگرام را پردازش کن
        update_data = json.loads(await request.text())
        update = Update.de_json(data=update_data, bot=application.bot)
        await application.process_update(update)

    # همیشه یک پاسخ موفقیت‌آمیز برگردان
    return "OK"