from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from database import main_db

router_commands = Router()

@router_commands.message(Command("start"))
async def start_handler(message: Message):
    await message.answer("Привет!")


@router_commands.message(Command("books"))
async def show_books(message: Message):
    books = await main_db.get_books()

    if not books:
        await message.answer("В библиотеке пока нет книг.")
        return

    for book in books:
        await message.answer(f"Номер: {book[0]}\nНазвание: {book[1]}\nАвтор: {book[2]}\nЖанр: {book[3]}")