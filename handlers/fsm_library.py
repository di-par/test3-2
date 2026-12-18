from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database import main_db

router_fsm = Router()


class AddBook(StatesGroup):
    book_id = State()
    name = State()
    author = State()
    genre = State()


@router_fsm.message(Command("add_book"))
async def add_book_start(message: Message, state: FSMContext):
    await state.set_state(AddBook.book_id)
    await message.answer("Введите номер книги:")


@router_fsm.message(AddBook.book_id)
async def add_book_id(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Введите номер книги числом!")
        return

    await state.update_data(book_id=int(message.text))
    await state.set_state(AddBook.name)
    await message.answer("Введите название книги:")


@router_fsm.message(AddBook.name)
async def add_book_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(AddBook.author)
    await message.answer("Введите автора книги:")


@router_fsm.message(AddBook.author)
async def add_book_author(message: Message, state: FSMContext):
    await state.update_data(author=message.text)
    await state.set_state(AddBook.genre)
    await message.answer("Введите жанр книги:")


@router_fsm.message(AddBook.genre)
async def add_book_genre(message: Message, state: FSMContext):
    await state.update_data(genre=message.text)
    data = await state.get_data()

    await main_db.add_book(data["book_id"], data["name"], data["author"], data["genre"])

    await message.answer(f"Книга успешно добавлена!\nНомер: {data['book_id']}\nНазвание: {data['name']}\nАвтор: {data['author']}\nЖанр: {data['genre']}")

    await state.clear()