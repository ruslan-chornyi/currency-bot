import asyncio
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from dotenv import load_dotenv

from messages import format_rates
from rates import fetch_rates
from storage import load_settings

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

dp = Dispatcher()


@dp.message(CommandStart())
async def start_handler(message: types.Message):
    rates = await fetch_rates()
    settings = load_settings(user_id=message.from_user.id)
    text = format_rates(rates=rates, codes=settings.codes, base=settings.base)
    await message.answer(text)


async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())