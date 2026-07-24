from aiogram import types

import database
from keyboards.admin import admin_menu
from keyboards.user import get_menu


async def admin_panel(message: types.Message):
    await message.answer(
        "🛠 Админ-панель\n\n"
        "Выберите действие:",
        reply_markup=admin_menu
    )


async def users(message: types.Message):
    await message.answer(
        f"👥 Всего пользователей: {database.get_users_count()}"
    )


async def statistics(message: types.Message):
    await message.answer(
        "📊 Статистика\n\n"
        f"👥 Пользователей: {database.get_users_count()}"
    )


async def back(message: types.Message):
    await message.answer(
        "🏠 Главное меню",
        reply_markup=get_menu(message.from_user.id)
    )