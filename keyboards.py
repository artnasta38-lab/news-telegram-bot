from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

def get_main_keyboard() -> ReplyKeyboardMarkup:
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📰 IT и технологии"), KeyboardButton(text="🇷🇺 Россия")],
            [KeyboardButton(text="⚽ Спорт"), KeyboardButton(text="🌍 Мир")],
             [KeyboardButton(text="🔍 Поиск новостей"), KeyboardButton(text="❓ Помощь")]
        ],
        resize_keyboard=True
    )
    return keyboard
