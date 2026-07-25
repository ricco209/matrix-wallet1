from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    WebAppInfo
)

from config import ADMIN_ID


WEBAPP_URL = "https://matrix-wallet1.onrender.com"


def get_menu(user_id):
    menu = ReplyKeyboardMarkup(resize_keyboard=True)

    # Кнопка открытия Mini App
    btn_wallet = KeyboardButton(
        text="🚀 Matrix Wallet",
        web_app=WebAppInfo(url=WEBAPP_URL)
    )

    btn_profile = KeyboardButton("👤 Профиль")
    btn_help = KeyboardButton("ℹ️ Помощь")

    menu.add(btn_wallet)
    menu.add(btn_profile, btn_help)

    if user_id == ADMIN_ID:
        btn_admin = KeyboardButton("🛠 Админ-панель")
        menu.add(btn_admin)

    return menu