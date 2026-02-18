from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import asyncio
import os

TOKEN = os.environ.get("TOKEN")

requirements_text = """
نیازمندی‌های اولیه جهت آماده‌سازی و نصب اتوماسیون اداری

سیستم عامل:
Windows Server 2019 یا 2022

نرم افزار:
SQL Server 2019
SSMS
Office 2010 64bit

شبکه:
تنظیم Static IP
"""

browser_text = """
راهنمای تنظیمات مرورگر

استفاده از Chrome یا Edge
فعال بودن JavaScript
پاک کردن Cache
"""

faq = {
    "نیازمندی‌های اولیه": requirements_text,
    "راهنمای تنظیمات مرورگر": browser_text
}

keyboard = [
    ["نیازمندی‌های اولیه"],
    ["راهنمای تنظیمات مرورگر"]
]

reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "لطفا یکی از گزینه‌ها را انتخاب کنید:",
        reply_markup=reply_markup
    )

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text in faq:
        await update.message.reply_text(faq[text])

async def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT, handle))

    print("Bot is running...")
    await app.run_polling()

asyncio.run(main())
