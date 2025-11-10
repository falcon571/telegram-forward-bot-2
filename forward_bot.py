from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

BOT_TOKEN = "8533835059:AAEgHT-8T5lwE3gHqhX8RW0Noyu3r9Y0M8w"  # Bot tokeningiz
SOURCE_CHAT_ID = -1003499690138    # A guruh ID'si
TARGET_CHAT_ID = -1003241262717    # B guruh ID'si

async def forward_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.effective_message
    if msg.chat.id == SOURCE_CHAT_ID:
        try:
            await context.bot.forward_message(
                chat_id=TARGET_CHAT_ID,
                from_chat_id=msg.chat.id,
                message_id=msg.message_id
            )
            print(f"✅ Xabar yuborildi: {msg.message_id}")
        except Exception as e:
            print(f"⚠️ Xatolik: {e}")

if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, forward_messages))
    print("🤖 Bot ishga tushdi...")
    app.run_polling()
