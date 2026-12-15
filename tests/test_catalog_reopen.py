import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from library_management import DatabaseConnection, LibraryService


class CatalogReopenTests(unittest.TestCase):
    def test_reopen_after_edit_and_delete(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.addCleanup(DatabaseConnection.reset_for_tests)
        path = str(Path(folder.name) / "catalog.db")

        def reopen():
            DatabaseConnection.reset_for_tests()
            return LibraryService(DatabaseConnection(path))

        library = reopen()
        book = library.add_book(title="Draft", author="Zoë", year=2024)
        library.update_book(book.id, title="Final")
        library = reopen()
        saved = library.get_book(book.id)
        self.assertEqual((saved.title, saved.author, saved.year), ("Final", "Zoë", 2024))
        library.delete_book(book.id)
        self.assertEqual(reopen().list_books(), [])
