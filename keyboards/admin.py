from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

admin_menu = ReplyKeyboardMarkup(resize_keyboard=True)

admin_menu.add(KeyboardButton("👥 Пользователи"))
admin_menu.add(KeyboardButton("📊 Статистика"))
admin_menu.add(KeyboardButton("📢 Рассылка"))
admin_menu.add(KeyboardButton("⚙ Настройки"))
admin_menu.add(KeyboardButton("🔙 Главное меню"))