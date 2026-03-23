import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from dotenv import load_dotenv

from app1.handlers import router

async def main():
    load_dotenv()
    bot = Bot(token=os.getenv('TOKEN'), default=DefaultBotProperties())
    dp = Dispatcher()
    dp.startup.register(startup)
    dp.shutdown.register(shutdown)
    dp.include_router(router)
    await dp.start_polling(bot)

async def startup(dispatcher: Dispatcher):
    print("Бот запущен!")

async def shutdown(dispatcher: Dispatcher):
    print("Бот остановлен.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nБот выключен вручную.\n")

# .venv\Scripts\Activate.ps1 для входа
# cd "F:\PyCharm 2025.1.1.1\бот\prtfl1" для входа
# python runport.py запуск