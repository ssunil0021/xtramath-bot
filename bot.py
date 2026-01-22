from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8145411952:AAFFEvQvtEilPyv010pAJ7FxoeTPpEaQN4Y"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📘 Learn Topics", callback_data="learn")],
        [InlineKeyboardButton("📚 Books & PDFs", callback_data="books")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "👋 Welcome to XtraMath Bot!\n\nChoose what you want to do:",
        reply_markup=reply_markup
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "learn":
        keyboard = [
            [InlineKeyboardButton("Linear Algebra", callback_data="la")],
            [InlineKeyboardButton("Real Analysis", callback_data="ra")]
        ]
        await query.edit_message_text(
            "📘 Choose a subject:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif query.data == "books":
        keyboard = [
            [InlineKeyboardButton("Linear Algebra PDFs", callback_data="la_books")],
            [InlineKeyboardButton("Real Analysis PDFs", callback_data="ra_books")]
        ]
        await query.edit_message_text(
            "📚 Choose book section:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif query.data == "la":
        await query.edit_message_text("📐 Linear Algebra → Vector Spaces, Basis, Dimension")

    elif query.data == "ra":
        await query.edit_message_text("📊 Real Analysis → Sets, Functions, Sequences")

    elif query.data == "la_books":
        await query.edit_message_text("📘 Linear Algebra Books:\n\n1. Axler\n2. Hoffman & Kunze")

    elif query.data == "ra_books":
        await query.edit_message_text("📗 Real Analysis Books:\n\n1. Rudin\n2. Bartle")

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.run_polling()

if __name__ == "__main__":
    main()
