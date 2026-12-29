import asyncio
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from dotenv import load_dotenv

from messages import format_rates
from rates import fetch_rates

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

DEFAULT_BASE = "EUR"
DEFAULT_CODES = ["USD", "GBP", "NOK"]

dp = Dispatcher()


@dp.message(CommandStart())
async def start_handler(message: types.Message):
    rates = await fetch_rates()
    text = format_rates(rates, DEFAULT_CODES, DEFAULT_BASE)
    await message.answer(text)


async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())