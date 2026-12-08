import argparse

from .database import DatabaseConnection
from .observer import ConsoleNotifier
from .service import LibraryService


def _book_text(book) -> str:
    details = f" ({book.year})" if book.year is not None else ""
    isbn = f", ISBN {book.isbn}" if book.isbn else ""
    return f"#{book.id}: {book.title} — {book.author}{details}{isbn}"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Manage a small library catalogue")
    parser.add_argument("--database", default="library.db", help="SQLite path (default: library.db)")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="add a book")
    _book_options(add, required=True)
    list_cmd = commands.add_parser("list", help="list books")
    commands.add_parser("get", help="show one book").add_argument("id", type=int)
    update = commands.add_parser("update", help="update a book")
    update.add_argument("id", type=int)
    _book_options(update, required=False)
    commands.add_parser("delete", help="delete a book").add_argument("id", type=int)
    return parser


def _book_options(parser, *, required: bool) -> None:
    parser.add_argument("--title", required=required)
    parser.add_argument("--author", required=required)
    parser.add_argument("--year", type=int)
    parser.add_argument("--isbn")


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    service = LibraryService(DatabaseConnection(args.database))
    service.subscribe(ConsoleNotifier())
    if args.command == "add":
        print(_book_text(service.add_book(title=args.title, author=args.author, year=args.year, isbn=args.isbn)))
    elif args.command == "list":
        for book in service.list_books():
            print(_book_text(book))
    elif args.command == "get":
        book = service.get_book(args.id)
        if not book:
            print(f"Book #{args.id} not found")
            return 1
        print(_book_text(book))
    elif args.command == "update":
        changes = {key: value for key, value in vars(args).items() if key in {"title", "author", "year", "isbn"} and value is not None}
        book = service.update_book(args.id, **changes)
        if not book:
            print(f"Book #{args.id} not found")
            return 1
        print(_book_text(book))
    elif args.command == "delete":
        book = service.delete_book(args.id)
        if not book:
            print(f"Book #{args.id} not found")
            return 1
        print(f"Deleted {_book_text(book)}")
    return 0

