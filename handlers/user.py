from aiogram import types

import database
from pages.home import home_text, home_keyboard


async def start(message: types.Message):
    # Сохраняем пользователя
    database.add_user(
        message.from_user.id,
        message.from_user.full_name,
        message.from_user.username
    )

    # Отправляем главную страницу
    await message.answer(
        home_text(message.from_user.first_name),
        reply_markup=home_keyboard(),
        parse_mode="HTML"
    )


async def profile(message: types.Message):
    await message.answer(
        f"👤 Имя: {message.from_user.full_name}\n"
        f"🆔 ID: {message.from_user.id}\n"
        f"📛 Username: @{message.from_user.username}"
    )


async def help_command(message: types.Message):
    await message.answer(
        "ℹ️ Это тестовая версия Web3 Dashboard.\n\n"
        "Скоро здесь появится работа с кошельками и блокчейном."
    )