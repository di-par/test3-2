table_books= """
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER NOT NULL,
        name TEXT,
        author TEXT
    )
"""
insert_books = "INSERT INTO books (book_id, name, author) VALUES (?, ?, ?)"


table_books_detail = """
    CREATE TABLE IF NOT EXISTS books_detail (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER NOT NULL,
        genre TEXT
    )
"""
insert_books_detail = "INSERT INTO books_detail (book_id, genre) VALUES (?, ?)"


get_books = """
SELECT b.book_id, name, author, genre
FROM books b
INNER JOIN books_detail bd on b.book_id = bd.book_id;
"""

