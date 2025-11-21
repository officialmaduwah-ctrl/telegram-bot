from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8571364068:AAGKOIeQAHMOiUND7S_hW1mJIlT0lg_Wfzk"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id

    # Send three images
    await context.bot.send_photo(chat_id, photo=open("image1.jpg", "rb"))
    await context.bot.send_photo(chat_id, photo=open("image2.jpg", "rb"))
    await context.bot.send_photo(chat_id, photo=open("image3.jpg", "rb"))

    # Buttons
    keyboard = [
        [InlineKeyboardButton("Biology", callback_data="bio")],
        [InlineKeyboardButton("Physics", callback_data="phy")],
        [InlineKeyboardButton("Chemistry", callback_data="chem")]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Select a subject:", reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "bio":
        await query.message.reply_photo(photo=open("image2.jpg", "rb"))
    elif query.data == "phy":
        await query.message.reply_photo(photo=open("image1.jpg", "rb"))
    elif query.data == "chem":
        await query.message.reply_text("Coming soon!")

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    app.run_polling()

if __name__ == "__main__":
    main()
