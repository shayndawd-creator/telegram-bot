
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

BAD_WORDS = [
"کص",
"کس",
"کون",
"گوه",
"جاکش",
"حرومزاده",
"مادرجنده",
"پدرسگ",
"بی‌شرف",
"لاشی",
"کونی",
"کصخل",
"جنده",
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
await update.message.reply_text(
"سلام 👋 ربات فعاله و آماده به کاره."
)

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
for member in update.message.new_chat_members:
await update.message.reply_text(
f"خوش اومدی {member.first_name} 👋"
)

async def filter_bad_words(
update: Update,
context: ContextTypes.DEFAULT_TYPE
):
if not update.message or not update.message.text:
return

text = update.message.text.lower()

for word in BAD_WORDS:
if word in text:
try:
await update.message.delete()
except Exception:
pass
return

async def add_admin(
update: Update,
context: ContextTypes.DEFAULT_TYPE
):
await update.message.reply_text(
"برای ادمین کردن، باید کاربر موردنظر را ریپلای کنی."
)

async def ban_user(
update: Update,
context: ContextTypes.DEFAULT_TYPE
):
if not update.message.reply_to_message:
await update.message.reply_text(
"روی پیام کاربر ریپلای کن و /ban بزن."
)
return

user_id = update.message.reply_to_message.from_user.id

try:
await context.bot.ban_chat_member(
chat_id=update.effective_chat.id,
user_id=user_id,
)
await update.message.reply_text("کاربر بن شد ✅")
except Exception:
await update.message.reply_text(
"نتونستم کاربر رو بن کنم. ربات باید دسترسی ادمین داشته باشه."
)

async def mute_user(
update: Update,
context: ContextTypes.DEFAULT_TYPE
):
if not update.message.reply_to_message:
await update.message.reply_text(
"روی پیام کاربر ریپلای کن و /mute بزن."
)
return

user_id = update.message.reply_to_message.from_user.id

try:
await context.bot.restrict_chat_member(
chat_id=update.effective_chat.id,
user_id=user_id,
permissions={
"can_send_messages": False,
"can_send_audios": False,
"can_send_documents": False,
"can_send_photos": False,
"can_send_videos": False,
"can_send_video_notes": False,
"can_send_voice_notes": False,
"can_send_polls": False,
"can_send_other_messages": False,
},
)
await update.message.reply_text("کاربر ساکت شد 🔇")
except Exception:
await update.message.reply_text(
"نتونستم کاربر رو ساکت کنم. ربات باید ادمین باشه."
)

async def set_title(
update: Update,
context: ContextTypes.DEFAULT_TYPE
):
if not update.message.reply_to_message:
await update.message.reply_text(
"روی پیام کاربر ریپلای کن و بنویس:\n/title لقب"
)
return

if not context.args:
await update.message.reply_text(
"مثال:\n/title مدیر"
)
return

title = " ".join(context.args)
user_id = update.message.reply_to_message.from_user.id

try:
await context.bot.set_chat_administrator_custom_title(
chat_id=update.effective_chat.id,
user_id=user_id,
custom_title=title,
)
await update.message.reply_text("لقب تنظیم شد ✅")
except Exception:
await update.message.reply_text(
"نتونستم لقب رو تنظیم کنم. ربات باید ادمین گروه باشه."
)

def main():
app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("admin", add_admin))
app.add_handler(CommandHandler("ban", ban_user))
app.add_handler(CommandHandler("mute", mute_user))
app.add_handler(CommandHandler("title", set_title))

app.add_handler(
MessageHandler(
filters.StatusUpdate.NEW_CHAT_MEMBERS,
welcome
)
)

app.add_handler(
MessageHandler(
filters.TEXT & ~filters.COMMAND,
filter_bad_words
)
)

print("ربات روشن شد! ✅")
app.run_polling()

if name == "main":
main()
