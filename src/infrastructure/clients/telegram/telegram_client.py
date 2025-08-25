import telegram
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, ConversationHandler, filters, MessageHandler
import logging
from datetime import datetime
import src.models.rate as rate

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

class TelegramBotClient:
    def __init__(self, token):
        self.bot = telegram.Bot(token)
        self.application = ApplicationBuilder().token(token).build()
        self.start_handler = CommandHandler('start', self.start)
        self.application.add_handler(self.start_handler)
        self.ASK_DATE = 1
        self.conv = ConversationHandler(
            entry_points=[MessageHandler(filters.Regex("^Узнать курс"), self.ask_for_rate)],
            states={self.ASK_DATE: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.show_rate)]},
            fallbacks=[CommandHandler("start", self.start)],
        )
        self.application.add_handler(self.conv)

    async def get_me(self):
        async with self.bot:
            return await self.bot.get_me()

    async def get_updates(self):
        async with self.bot:
            return await self.bot.get_updates()

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        keyboard = [['Узнать курс']]
        markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
        await update.message.reply_text("Чем помочь: ", reply_markup=markup)

    async def ask_for_rate(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text("Введите дату в формате ДД.ММ.ГГГГ:")
        return self.ASK_DATE

    async def show_rate(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_date = update.message.text
        date_ = datetime.strptime(user_date, "%d.%m.%Y")
        rate_ = rate.get(date_)
        await update.message.reply_text(f"Курс на {user_date}: {rate_}")
        return ConversationHandler.END
    # def add_handler(self, *handlers):
    #     for handler in handlers:
    #         self.application.add_handler(handler)

    async def run(self):
        await self.application.initialize()
        await self.application.start()
        await self.application.updater.start_polling()

    async def stop(self):
        await self.application.updater.stop()
        await self.application.stop()
        await self.application.shutdown()