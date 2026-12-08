from dataclasses import dataclass


@dataclass(frozen=True)
class Book:
    """A book as it appears in the library catalogue."""

    id: int | None
    title: str
    author: str
    year: int | None = None
    isbn: str | None = None

