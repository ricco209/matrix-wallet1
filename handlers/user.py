from aiogram import types

import database

from pages.home import home_text, home_keyboard
from keyboards.user import get_menu


async def start(message: types.Message):
    # Сохраняем пользователя
    database.add_user(
        message.from_user.id,
        message.from_user.full_name,
        message.from_user.username
    )

    # Показываем клавиатуру с кнопкой открытия Mini App
    await message.answer(
        "🚀 Добро пожаловать в Matrix Wallet!",
        reply_markup=get_menu(message.from_user.id)
    )

    # Отправляем красивое главное меню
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