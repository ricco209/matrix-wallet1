from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def home_text(first_name: str):
    return (
        "━━━━━━━━━━━━━━━━━━\n\n"
        "🚀 <b>Web3 Dashboard</b>\n\n"
        f"Добро пожаловать, <b>{first_name}</b>!\n\n"
        "🟢 Статус: Online\n\n"
        "Выберите раздел 👇"
    )


def home_keyboard():
    keyboard = InlineKeyboardMarkup(row_width=2)

    keyboard.add(
        InlineKeyboardButton("👛 Wallet", callback_data="wallet"),
        InlineKeyboardButton("📈 Portfolio", callback_data="portfolio")
    )

    keyboard.add(
        InlineKeyboardButton("⚙ Settings", callback_data="settings"),
        InlineKeyboardButton("ℹ About", callback_data="about")
    )

    return keyboard