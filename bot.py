from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8246374503:AAFtIc3GNB8Bb7o0XPHNRgvzR9WxO3FVueE"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 أهلاً بك في بوت الجامعة\n\n"
        "📚 يمكنك من هنا تحميل المحاضرات\n"
        "📝 ومعرفة الخطة الدراسية\n\n"
        "سيتم تطوير البوت قريبًا 🚀"
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("البوت يعمل الآن...")
app.run_polling()
