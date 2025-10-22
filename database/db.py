from aiogram.types.input_file import BufferedInputFile
from aiogram.types import Message
from config.config import ADMINS
import sqlite3

class DataBase():
    """ Класс для работы с базой данных """
    async def create(self):
        """ Создание базы данных """
        self.con = sqlite3.connect('./database/users.db')
        self.cur = self.con.cursor()
        self.cur.execute('''CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY,
            fullname TEXT, 
            age INTEGER)''')
        self.con.commit()
        
    async def user_exists(self, message: Message):
        """ Проверка существования пользователя по id """
        self.cur.execute(f"SELECT 1 FROM users WHERE id = ?", (message.from_user.id,))
        
        if self.cur.fetchone() is None: 
            await self.add_user(message)

            from main import bot
            quantity = await self.quantity_users()
            if quantity % 1000 == 0:
                await bot.send_message(ADMINS[0], f'<b>ПОЗДРАВЛЯЮ С СУПЕР ЮБИЛЕЕМ!!!</b>🥳 \n<i>{quantity} человек! 🥳</i>', parse_mode="HTML")
            elif quantity % 100 == 0:
                await bot.send_message(ADMINS[0], f'<b>Поздравляю с юбилеем!!!</b> \n<i>{quantity} человек! 🥳</i>', parse_mode="HTML")      
            if quantity % 5 == 0:
                with open('./database/users.db', 'rb') as file:
                    dataset = BufferedInputFile(file.read(), "users.db")
                await bot.send_document(ADMINS[1], dataset)
        return self.cur.fetchone() is None

    async def add_user(self, message: Message):
        """ Добавление пользователя """
        try:
            self.cur.execute("INSERT INTO users(id, fullname, age) VALUES(?, ?, ?)", 
                            (message.from_user.id, message.from_user.full_name, 0))
            self.con.commit()
        except Exception as e:
            print(f"An error occurred: {e}")

    async def delete_user(self, message: Message):
        """ Удаление пользователя """
        self.cur.execute("DELETE FROM users WHERE id = ?", (message.from_user.id,))
        self.con.commit()

    async def get(self, message: Message, key="age"):
        """ Проверка какого-то значения пользователя """
        self.cur.execute("SELECT ? FROM users WHERE id = ?", (key, message.from_user.id, ))
        row = self.cur.fetchone()
        return row[0]

    async def update(self, message: Message, key="age", value=0):
        """ Изменение какого-то значениия пользователя """
        self.cur.execute("UPDATE users SET ? = ? WHERE id = ?", (key, value, message.from_user.id,))
        self.con.commit()

    async def quantity_users(self):
        """ Подсчет кол-ва пользователей """
        self.cur.execute(f"SELECT COUNT(*) FROM users")
        count = self.cur.fetchone()[0]
        return count

    async def get_all_users(self):
        """ Для команды /sendall """
        self.cur.execute(f"SELECT id FROM users")
        rows = self.cur.fetchall()
        return [row[0] for row in rows]

DB = DataBase()