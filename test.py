import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    print("❌ Токен не найден! Проверь файл .env")
    exit()

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("✅ Бот работает! Если ты это видишь — всё ок!")

async def main():
    print("🚀 Бот запускается...")
    await dp.start_polling(bot)

asyncio.run(main())
