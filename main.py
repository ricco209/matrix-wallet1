import logging

from aiogram import Bot, Dispatcher, executor

from config import BOT_TOKEN
import database

from handlers.user import start, profile, help_command
from handlers.admin import (
    admin_panel,
    users,
    statistics,
    back
)
logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

database.create_table()

dp.register_message_handler(start, commands=["start"])
dp.register_message_handler(profile, text="👤 Профиль")
dp.register_message_handler(help_command, text="ℹ️ Помощь")
dp.register_message_handler(admin_panel, text="🛠 Админ-панель")
dp.register_message_handler(users, text="👥 Пользователи")
dp.register_message_handler(statistics, text="📊 Статистика")
dp.register_message_handler(back, text="🔙 Главное меню")

if __name__ == "__main__":
    print("✅ Бот запускается...")
    executor.start_polling(dp, skip_updates=True)