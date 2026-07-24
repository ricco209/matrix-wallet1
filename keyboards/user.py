from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from config import ADMIN_ID


def get_menu(user_id):
    menu = ReplyKeyboardMarkup(resize_keyboard=True)

    btn_profile = KeyboardButton("👤 Профиль")
    btn_help = KeyboardButton("ℹ️ Помощь")

    menu.add(btn_profile)
    menu.add(btn_help)

    if user_id == ADMIN_ID:
        btn_admin = KeyboardButton("🛠 Админ-панель")
        menu.add(btn_admin)

    return menu