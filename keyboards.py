from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from config import ADMIN_ID

main_menu = ReplyKeyboardMarkup(resize_keyboard=True)

btn_profile = KeyboardButton("👤 Профиль")
btn_help = KeyboardButton("ℹ️ Помощь")

main_menu.add(btn_profile)
main_menu.add(btn_help)


def get_menu(user_id):
    menu = ReplyKeyboardMarkup(resize_keyboard=True)

    menu.add(btn_profile)
    menu.add(btn_help)

    if user_id == ADMIN_ID:
        menu.add(KeyboardButton("🛠 Админ-панель"))

    return menu