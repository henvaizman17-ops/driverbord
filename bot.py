import os, json
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN", "PUT_YOUR_TOKEN_HERE")
DISPATCHER_ID = 648078274
WEBAPP_URL = "https://ronaldo00980.github.io/driverbord/"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb = [[InlineKeyboardButton("🚕 פתח Driverbord", web_app=WebAppInfo(url=WEBAPP_URL))]]
    await update.message.reply_text("ברוך הבא ל-Driverbord 🚕\nהפרטים שלך חסויים - רק הסדרן רואה אותם.", reply_markup=InlineKeyboardMarkup(kb))

async def on_webapp_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try: data = json.loads(update.message.web_app_data.data)
    except: return
    user = update.effective_user
    if data.get("action") == "new_driver":
        d = data["driver"]
        await context.bot.send_message(DISPATCHER_ID, f"🔒 נהג חדש ממתין לאישור - חסוי!\n\n👤 שם: {d['name']}\n📞 טלפון: {d['phone']}\n🚗 רכב: {d['car']}\n📍 אזור: {d['area']}\nID: {user.id}\n\nרק אתה רואה את זה. אשר באפליקציה.")
        await update.message.reply_text("✅ הבקשה נשלחה לסדרן בלבד. אף נהג אחר לא רואה אותה.")
        return
    if data.get("action") == "take_job":
        j = data["job"]
        await context.bot.send_message(DISPATCHER_ID, f"🚕 נהג רוצה לקחת עבודה\n\n{j['from']} ➜ {j['to']}\n₪{j['price']} | {j['time']}\nנהג ID: {user.id} | @{user.username or 'ללא'}")
        await update.message.reply_text("✅ נשלח לסדרן בלבד.")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, on_webapp_data))
    print("Bot running - Private Dispatcher Mode - ID 648078274")
    app.run_polling()

if __name__ == "__main__":
    main()
