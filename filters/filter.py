from aiogram.filters import BaseFilter
from aiogram.types import Message
from config.config import ADMINS

class IsAdmin(BaseFilter):
    """ Администратор """
    async def __call__(self, message: Message):
        return message.from_user.id in ADMINS