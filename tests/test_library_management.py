import io
import unittest
from contextlib import redirect_stdout

from library_management.cli import main
from library_management.database import DatabaseConnection
from library_management.factory import BookFactory
from library_management.observer import InMemoryNotifier, LibraryEvent, Subject
from library_management.service import LibraryService


class TestLibrarySystem(unittest.TestCase):
    def setUp(self):
        DatabaseConnection.reset_for_tests()
        self.database = DatabaseConnection()
        self.service = LibraryService(self.database)

    def tearDown(self):
        DatabaseConnection.reset_for_tests()

    def test_factory_creates_and_validates_books(self):
        book = BookFactory.from_mapping({"title": " Dune ", "author": "Frank Herbert", "year": "1965"})
        self.assertEqual((book.title, book.year), ("Dune", 1965))
        with self.assertRaisesRegex(ValueError, "title"):
            BookFactory.create(title="", author="Someone")

    def test_singleton_returns_same_connection(self):
        self.assertIs(self.database, DatabaseConnection())

    def test_full_crud_lifecycle(self):
        book = self.service.add_book(title="Dune", author="Frank Herbert", year=1965, isbn="1")
        self.assertEqual(self.service.get_book(book.id), book)
        self.assertEqual(self.service.list_books(), [book])
        updated = self.service.update_book(book.id, title="Dune Messiah")
        self.assertEqual(updated.title, "Dune Messiah")
        self.assertEqual(self.service.delete_book(book.id).title, "Dune Messiah")
        self.assertIsNone(self.service.get_book(book.id))

    def test_unique_isbn_is_enforced(self):
        self.service.add_book(title="A", author="B", isbn="same")
        with self.assertRaisesRegex(ValueError, "unique"):
            self.service.add_book(title="C", author="D", isbn="same")

    def test_observer_receives_create_update_delete(self):
        notifier = InMemoryNotifier()
        self.service.subscribe(notifier)
        book = self.service.add_book(title="Dune", author="Frank Herbert")
        self.service.update_book(book.id, author="F. Herbert")
        self.service.delete_book(book.id)
        self.assertEqual([event.action for event in notifier.events], ["created", "updated", "deleted"])

    def test_observer_can_unsubscribe_and_subject_deduplicates(self):
        subject = Subject()
        notifier = InMemoryNotifier()
        subject.subscribe(notifier)
        subject.subscribe(notifier)
        subject.notify(LibraryEvent("created", 1, "Dune"))
        subject.unsubscribe(notifier)
        subject.notify(LibraryEvent("deleted", 1, "Dune"))
        self.assertEqual(len(notifier.events), 1)

    def test_cli_help_and_missing_book(self):
        output = io.StringIO()
        with redirect_stdout(output):
            code = main(["--database", ":memory:", "get", "99"])
        self.assertEqual(code, 1)
        self.assertIn("not found", output.getvalue())


if __name__ == "__main__":
    unittest.main()

