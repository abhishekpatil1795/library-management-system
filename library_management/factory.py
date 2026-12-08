from collections.abc import Mapping

from .models import Book


class BookFactory:
    """Factory for validated Book instances."""

    @staticmethod
    def create(*, title: str, author: str, year: int | None = None, isbn: str | None = None,
               book_id: int | None = None) -> Book:
        title = str(title).strip()
        author = str(author).strip()
        if not title:
            raise ValueError("title must not be empty")
        if not author:
            raise ValueError("author must not be empty")
        if year is not None:
            try:
                year = int(year)
            except (TypeError, ValueError) as exc:
                raise ValueError("year must be an integer") from exc
            if year < 0 or year > 9999:
                raise ValueError("year must be between 0 and 9999")
        isbn = str(isbn).strip() if isbn is not None else None
        return Book(book_id, title, author, year, isbn or None)

    @classmethod
    def from_mapping(cls, data: Mapping[str, object]) -> Book:
        return cls.create(
            book_id=data.get("id"), title=data.get("title", ""),
            author=data.get("author", ""), year=data.get("year"), isbn=data.get("isbn"),
        )

