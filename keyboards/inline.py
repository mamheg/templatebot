from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram import types

builder_inline_tts = InlineKeyboardBuilder()
builder_inline_tts.add(types.InlineKeyboardButton(text=f'Озвучить текст 🔉', callback_data="tts_text"))