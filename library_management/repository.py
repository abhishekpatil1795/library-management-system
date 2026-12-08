import sqlite3

from .database import DatabaseConnection
from .factory import BookFactory
from .models import Book


class BookRepository:
    def __init__(self, database: DatabaseConnection):
        self.database = database

    def create(self, book: Book) -> Book:
        try:
            cursor = self.database.connection.execute(
                "INSERT INTO books(title, author, year, isbn) VALUES (?, ?, ?, ?)",
                (book.title, book.author, book.year, book.isbn),
            )
            self.database.connection.commit()
        except sqlite3.IntegrityError as exc:
            raise ValueError("isbn must be unique") from exc
        return BookFactory.create(book_id=cursor.lastrowid, title=book.title, author=book.author,
                                  year=book.year, isbn=book.isbn)

    def get(self, book_id: int) -> Book | None:
        row = self.database.connection.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        return self._to_book(row) if row else None

    def list(self) -> list[Book]:
        rows = self.database.connection.execute("SELECT * FROM books ORDER BY id").fetchall()
        return [self._to_book(row) for row in rows]

    def update(self, book_id: int, **changes: object) -> Book | None:
        current = self.get(book_id)
        if current is None:
            return None
        updated = BookFactory.create(book_id=book_id, title=changes.get("title", current.title),
                                     author=changes.get("author", current.author),
                                     year=changes.get("year", current.year), isbn=changes.get("isbn", current.isbn))
        try:
            self.database.connection.execute(
                "UPDATE books SET title=?, author=?, year=?, isbn=? WHERE id=?",
                (updated.title, updated.author, updated.year, updated.isbn, book_id),
            )
            self.database.connection.commit()
        except sqlite3.IntegrityError as exc:
            raise ValueError("isbn must be unique") from exc
        return updated

    def delete(self, book_id: int) -> Book | None:
        current = self.get(book_id)
        if current is None:
            return None
        self.database.connection.execute("DELETE FROM books WHERE id = ?", (book_id,))
        self.database.connection.commit()
        return current

    @staticmethod
    def _to_book(row: sqlite3.Row) -> Book:
        return BookFactory.from_mapping(dict(row))

