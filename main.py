from aiogram.filters.command import Command
from aiogram import Bot, Dispatcher, types
from aiogram.methods import DeleteWebhook
from aiogram import F
import logging
import asyncio

from config.config import *

from keyboards.keyboard import builder_modes

from utils import different_text as dt

from handlers import admin, user

from database.db import DB

logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_BOT)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await DB.user_exists(message)
    await message.answer(dt.start_text.format(message.from_user.first_name), disable_web_page_preview=True)

async def main():
    await DB.create()
    
    dp.include_router(admin.router)
    dp.include_router(user.router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())