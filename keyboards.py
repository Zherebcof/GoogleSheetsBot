from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

# Главная клавиатура
main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📝 Записать расход"), KeyboardButton(text="💰 Записать доход")],
        [KeyboardButton(text="📊 Отчет")]
    ],
    resize_keyboard=True
)