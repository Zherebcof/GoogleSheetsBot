import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from handlers import router  # Импортируем наш роутер

# Включаем логирование, чтобы видеть ошибки
logging.basicConfig(level=logging.INFO)


async def main():
    # Создаем объекты
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Подключаем роутер с хендлерами
    dp.include_router(router)

    print("Бот запущен!")
    # Запускаем поллинг
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен")