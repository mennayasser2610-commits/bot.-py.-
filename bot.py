from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from datetime import datetime

TOKEN = "8510125417:AAFqpyKow6wtQakIkDbzjDxalcabVN8er48"

users = {}

def active(user_id):
    return user_id in users and users[user_id] > datetime.now()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["🤖 AI", "💳 اشتراك"], ["📊 حسابي"]]
    await update.message.reply_text(
        "أهلاً 👋",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    text = update.message.text

    if text == "💳 اشتراك":
        await update.message.reply_text("شهر = 150 جنيه 💰")

    elif text == "📊 حسابي":
        if active(uid):
            await update.message.reply_text("اشتراكك شغال ✅")
        else:
            await update.message.reply_text("غير مشترك ❌")

    elif text == "🤖 AI":
        if not active(uid):
            await update.message.reply_text("لازم تشترك الأول ❌")
            return
        context.user_data["ai"] = True
        await update.message.reply_text("ابعت سؤالك 🤖")

    else:
        if context.user_data.get("ai"):
            await update.message.reply_text("🤖 " + text)

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

if __name__ == "__main__":
    app.run_polling()
