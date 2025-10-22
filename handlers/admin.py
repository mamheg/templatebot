from aiogram.types.input_file import BufferedInputFile
from aiogram.filters.command import Command
from aiogram import F, Router
from aiogram import types

from filters.filter import IsAdmin

from database.db import DB

async def sendall(message):
    from main import bot
    '''
        Рассылка сообщений всем пользователям 
    '''
    text = message.html_text[9:]
    users = await DB.get_all_users()

    """ Просто текст """
    for id in users:
        try:
            await bot.send_message(id, text, parse_mode="HTML")
        except:
            pass
    
    """ Текст с картинкой """
    # path = 'update_photo#2.jpg'
    # with open(path, 'rb') as file:
    #     photo = BufferedInputFile(file.read(), "photo")
    
    # for id in users:
    #     try:
    #         await bot.send_photo(id, photo=photo, caption=text, parse_mode="HTML")
    #     except:
    #         pass

async def users(message):
    '''
        Подсчет количества пользователей
    '''
    await message.answer(f'Количество пользователей: {await DB.quantity_users()}')


router = Router()

@router.message(Command("sendall"), IsAdmin())
async def cmd_update(message: types.Message):
    await sendall(message)

@router.message(Command("users"), IsAdmin())
async def cmd_update(message: types.Message):
    await users(message)
