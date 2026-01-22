import json
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8145411952:AAFFEvQvtEilPyv010pAJ7FxoeTPpEaQN4Y"

with open("data.json", "r") as f:
    DATA = json.load(f)

app = ApplicationBuilder().token(TOKEN).build()

# ---------------- START ----------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("📘 Learn Topics", callback_data="learn"),
            InlineKeyboardButton("📚 Books & PDFs", callback_data="books")
        ]
    ]
    await update.message.reply_text(
        "🚀 Welcome to Xtra Math Bot",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

# ---------------- LEARN ----------------
async def learn(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    subjects = list(DATA["learn"].keys())

    keyboard = [[InlineKeyboardButton(s, callback_data=f"learn_{s}")] for s in subjects]
    keyboard.append([InlineKeyboardButton("🔙 Back", callback_data="start")])

    await q.edit_message_text("📘 Choose subject:", reply_markup=InlineKeyboardMarkup(keyboard))

# ---------------- BOOKS ----------------
async def books(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    subjects = list(DATA["books"].keys())

    keyboard = [[InlineKeyboardButton(s, callback_data=f"books_{s}")] for s in subjects]
    keyboard.append([InlineKeyboardButton("🔙 Back", callback_data="start")])

    await q.edit_message_text("📚 Choose subject:", reply_markup=InlineKeyboardMarkup(keyboard))

# ---------------- SUBJECT → TOPICS ----------------
async def subject(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    data = q.data

    if data.startswith("learn_"):
        subject = data.replace("learn_", "")
        topics = list(DATA["learn"][subject].keys())
        keyboard = [[InlineKeyboardButton(t, callback_data=f"topic_{subject}_{t}")] for t in topics]
        keyboard.append([InlineKeyboardButton("🔙 Back", callback_data="learn")])
        await q.edit_message_text(f"{subject} → Topics:", reply_markup=InlineKeyboardMarkup(keyboard))

    elif data.startswith("books_"):
        subject = data.replace("books_", "")
        books_list = DATA["books"][subject]
        text = f"📚 {subject} Books:\n\n" + "\n".join(books_list)
        keyboard = [[InlineKeyboardButton("🔙 Back", callback_data="books")]]
        await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard))

# ---------------- TOPIC CONTENT ----------------
async def topic(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    _, subject, topic = q.data.split("_", 2)
    info = DATA["learn"][subject][topic]

    text = f"📌 {topic}\n\n"

    if "youtube" in info:
        text += "🎥 YouTube:\n" + "\n".join(info["youtube"]) + "\n\n"
    if "web" in info:
        text += "🌐 Web:\n" + "\n".join(info["web"])

    keyboard = [[InlineKeyboardButton("🔙 Back", callback_data=f"learn_{subject}")]]
    await q.edit_message_text(text or "Coming soon...", reply_markup=InlineKeyboardMarkup(keyboard))

# ---------------- HANDLERS ----------------
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(start, pattern="^start$"))
app.add_handler(CallbackQueryHandler(learn, pattern="^learn$"))
app.add_handler(CallbackQueryHandler(books, pattern="^books$"))
app.add_handler(CallbackQueryHandler(subject, pattern="^(learn_|books_)"))
app.add_handler(CallbackQueryHandler(topic, pattern="^topic_"))

app.run_polling(close_loop=False)

