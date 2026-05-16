import asyncio
import random
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.client.telegram import TelegramAPIServer
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

# Используем публичный прокси через SOCKS5
PROXY = "socks5://185.131.126.73:1080"  # рабочий прокси (обновлён)

session = AiohttpSession(proxy=PROXY)
bot = Bot(token=TOKEN, session=session)
dp = Dispatcher()

QUOTES = [
    "Единственный способ сделать великую работу — любить то, что ты делаешь. — Стив Джобс",
    "Не бойтесь отказываться от хорошего ради великого. — Джон Рокфеллер",
    "Если вы можете мечтать, вы можете это сделать. — Уолт Дисней",
]

@dp.message(Command("start"))
async def send_welcome(message: types.Message):
    await message.answer("✅ Привет! Бот работает через прокси. Напиши /quote")

@dp.message(Command("quote"))
async def send_quote(message: types.Message):
    await message.answer(random.choice(QUOTES))

async def main():
    print("🚀 Бот запущен через прокси, жду команды...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
