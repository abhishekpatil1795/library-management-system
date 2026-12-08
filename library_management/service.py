from .database import DatabaseConnection
from .factory import BookFactory
from .models import Book
from .observer import LibraryEvent, Subject
from .repository import BookRepository


class LibraryService(Subject):
    """Application service coordinating CRUD and observer notifications."""

    def __init__(self, database: DatabaseConnection | None = None) -> None:
        super().__init__()
        self.repository = BookRepository(database or DatabaseConnection())

    def add_book(self, **data: object) -> Book:
        book = self.repository.create(BookFactory.create(**data))
        self.notify(LibraryEvent("created", book.id, book.title))
        return book

    def get_book(self, book_id: int) -> Book | None:
        return self.repository.get(book_id)

    def list_books(self) -> list[Book]:
        return self.repository.list()

    def update_book(self, book_id: int, **changes: object) -> Book | None:
        book = self.repository.update(book_id, **changes)
        if book:
            self.notify(LibraryEvent("updated", book.id, book.title))
        return book

    def delete_book(self, book_id: int) -> Book | None:
        book = self.repository.delete(book_id)
        if book:
            self.notify(LibraryEvent("deleted", book.id, book.title))
        return book

