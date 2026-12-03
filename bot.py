import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("💰 Buy USDT", callback_data="buy")],
        [InlineKeyboardButton("💵 Sell USDT", callback_data="sell")],
        [InlineKeyboardButton("📊 Rates", callback_data="rates")],
        [InlineKeyboardButton("🆘 Support", callback_data="support")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Welcome to USDT Swift Bot! 🚀\n\nChoose an option below:",
        reply_markup=reply_markup
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "buy":
        await query.edit_message_text("To Buy USDT, send your amount.\nExample: Buy 100 USDT")
    elif query.data == "sell":
        await query.edit_message_text("To Sell USDT, send your amount.\nExample: Sell 100 USDT")
    elif query.data == "rates":
        await query.edit_message_text("Current Rate: 1 USDT = ₦1,650\nRate changes daily.")
    elif query.data == "support":
        await query.edit_message_text("Contact support: @YourUsername")

def main():
    if not TOKEN:
        print("ERROR: BOT_TOKEN not found!")
        return
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
