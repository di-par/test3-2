import aiosqlite
from database import queries

path_db = "database/bot.db"

async def create_table():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.table_books)
        await conn.execute(queries.table_books_detail)
        await conn.commit()

    print("База данных подключена!")

async def add_book(book_id, name, author, genre):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_books, (book_id, name, author))
        await conn.execute(queries.insert_books_detail,(book_id, genre))
        await conn.commit()


async def get_books():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.get_books)
        books = await cursor.fetchall()
        return books