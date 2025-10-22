from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram import types

builder_modes = ReplyKeyboardBuilder()

builder_modes.row(
    types.KeyboardButton(text=f'КНОПКА 1'),
    types.KeyboardButton(text=f'КНОПКА 2'),
    types.KeyboardButton(text=f'КНОПКА 3')
)

builder_modes.row(types.KeyboardButton(text=f'Помощь 🔴'))