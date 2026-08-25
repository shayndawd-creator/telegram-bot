import os
import logging

from telegram import Update
from telegram.ext import (
Application,
CommandHandler,
MessageHandler,
ContextTypes,
filters,
)

TOKEN = os.getenv("TOKEN")

logging.basicConfig(
format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
level=logging.INFO,
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
await update.message.reply_text("سلام 👋 ربات فعاله و آماده به کاره.")

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
if update.message and update.message.new_chat_members:
for member in update.message.new_chat_members:
await update.message.reply_text(
f"خوش اومدی {member.first_name} 👋"
)

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
if update.message and update.message.text:
await update.message.reply_text(update.message.text)

def main():
if not TOKEN:
raise ValueError("TOKEN پیدا نشد!")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(
MessageHandler(
filters.StatusUpdate.NEW_CHAT_MEMBERS,
welcome
)
)
app.add_handler(
MessageHandler(
filters.TEXT & ~filters.COMMAND,
echo
)
)

print("Bot is running...")
app.run_polling()

if name == "main":
main()
