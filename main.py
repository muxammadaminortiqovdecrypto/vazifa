from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
import asyncio
import logging

from load import *

from database import create_table, insert_user_info

logging.basicConfig(level=logging.INFO)

bot = Bot(token=Bot_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: types.Message):
    full_name= message.from_user.full_name
    user_name = message.from_user.username
    user_id = message.from_user.id
    await message.answer(f"Salom {full_name}!\n ur username: @{user_name}\n ur id raqamingiz: {user_id}")
    insert_user_info(user_id, full_name, user_name)
    await message.answer("Ro'yhatdan o'tdingiz!")
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    create_table()
    asyncio.run(main())

