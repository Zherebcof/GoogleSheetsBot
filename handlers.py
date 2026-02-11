from aiogram import Router, F, types
from aiogram.filters import Command
import gspread
from config import SPREADSHEET_ID, KEY_PATH
from keyboards import main_kb
from datetime import datetime

# Создаем роутер (вместо dp)
router = Router()

# Подключаем Гугл Таблицу (один раз при старте файла)
try:
    gc = gspread.service_account(filename=KEY_PATH)
    sh = gc.open_by_key(SPREADSHEET_ID)
    worksheet = sh.sheet1
except Exception as e:
    print(f"Ошибка Гугл Таблиц: {e}")


# Хендлер СТАРТ
@router.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Я бот-бухгалтер. Выбери действие:", reply_markup=main_kb)


# Хендлер для текстовых сообщений (Запись в таблицу)
@router.message(F.text)
async def handle_text(message: types.Message):
    try:
        # Пример простой записи: Дата | Кто | Текст
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        user = message.from_user.full_name
        text = message.text

        # Добавляем строку
        worksheet.append_row([now, user, text])
        await message.answer(f"✅ Записал: {text}")

    except Exception as e:
        await message.answer(f"Ошибка записи: {e}")