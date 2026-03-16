import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
WEBAPP_URL = os.environ.get("WEBAPP_URL", "")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    name = user.first_name if user else "O'yinchi"

    text = (
        f"Salom, {name}! 👋\n\n"
        f"🏆 *Kim bo'lmoqchi millioner?*\n"
        f"━━━━━━━━━━━━━━━\n\n"
        f"🎮 50 ta qiziqarli savol\n"
        f"📚 5 ta kategoriya\n"
        f"🆘 3 ta yordam: 50:50, Tomoshabin, Do'stga zang\n"
        f"💰 1,000,000 so'mgacha yutish imkoniyati!\n\n"
        f"Quyidagi tugmani bosib o'yinni boshlang! 👇"
    )

    keyboard = [
        [InlineKeyboardButton(
            text="🎮 O'yinni boshlash",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )],
        [InlineKeyboardButton(
            text="📊 Qoidalar",
            callback_data="rules"
        )]
    ]

    await update.message.reply_text(
        text,
        parse_mode='Markdown',
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🆘 *Yordam*\n\n"
        "✂️ *50:50* — 2 ta noto'g'ri javob o'chiriladi\n"
        "👥 *Tomoshabin* — Tomoshabin eng ko'p ovoz bergan javobni ko'rasiz\n"
        "📞 *Do'stga zang* — Do'stingiz maslahat beradi\n\n"
        "💡 Har bir yordam faqat 1 marta ishlatiladi!\n\n"
        "🏆 Himoyalangan pullar:\n"
        "• 5-savol: 1,000 so'm\n"
        "• 10-savol: 32,000 so'm\n"
        "• 15-savol: 1,000,000 so'm"
    )
    await update.message.reply_text(text, parse_mode='Markdown')


async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "rules":
        text = (
            "📜 *O'yin qoidalari*\n\n"
            "1️⃣ Har o'yinda 15 ta savol beriladi\n"
            "2️⃣ Har bir savolga 4 ta javob varianti\n"
            "3️⃣ Faqat 1 ta to'g'ri javob bor\n"
            "4️⃣ Noto'g'ri javob bersangiz — o'yin tugaydi\n"
            "5️⃣ Himoyalangan darajalarda pul saqlanadi\n"
            "6️⃣ Istalgan vaqtda 'Pulni olib ketish' tugmasi bilan o'yinni to'xtatishingiz mumkin\n\n"
            "🍀 Omad tilaymiz!"
        )
        await query.edit_message_text(text, parse_mode='Markdown')


def main():
    if not BOT_TOKEN:
        logger.error("BOT_TOKEN topilmadi! Railway Environment Variables ga qo'shing.")
        return

    if not WEBAPP_URL:
        logger.error("WEBAPP_URL topilmadi! Railway Environment Variables ga qo'shing.")
        return

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    from telegram.ext import CallbackQueryHandler
    app.add_handler(CallbackQueryHandler(callback_handler))

    logger.info("Bot ishga tushdi!")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
