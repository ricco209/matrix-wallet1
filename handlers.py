from config import ADMIN_ID
from aiogram import types

import database
from keyboards import get_menu


async def start(message: types.Message):
    database.add_user(
        message.from_user.id,
        message.from_user.full_name,
        message.from_user.username
    )
    menu = get_menu(message.from_user.id)

    print("User ID:", message.from_user.id)
    print("Admin ID:", ADMIN_ID)
    print("Equal:", message.from_user.id == ADMIN_ID)
    print(menu)

    await message.answer(
        f"👋 Привет, {message.from_user.first_name}!\n\n"
        "Добро пожаловать!",
        reply_markup=menu
    )

async def profile(message: types.Message):
    await message.answer(
        f"👤 Имя: {message.from_user.full_name}\n"
        f"🆔 ID: {message.from_user.id}\n"
        f"📛 Username: @{message.from_user.username}"
    )


async def help_command(message: types.Message):
    await message.answer(
        "ℹ️ Возможности бота:\n\n"
        "• 👤 Профиль\n"
        "• 💾 База данных\n"
        "• 🛠 Админ-панель (для администратора)"
    )


async def admin_panel(message: types.Message):
    await message.answer(
        f"🛠 Админ-панель\n\n"
        f"👥 Пользователей: {database.get_users_count()}"
    )