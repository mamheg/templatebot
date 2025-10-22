from aiogram.filters.command import Command
from aiogram import F, Router
from aiogram import types

from utils import different_text as dt

from config.config import VERSION

from keyboards.keyboard import builder_modes

router = Router()

@router.message(Command("update"))
async def cmd_update(message: types.Message):
    await message.answer(f"{VERSION} <i>Бот обновлен ✅</i>",  parse_mode="HTML", reply_markup=builder_modes.as_markup(resize_keyboard=True))

@router.message(F.text == 'Помощь 🔴')
async def tts_cmd(message: types.Message):
    await message.answer(dt.help_text.format(message.from_user.first_name), parse_mode="HTML")