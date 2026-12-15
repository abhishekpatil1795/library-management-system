import unittest

from library_management import DatabaseConnection, LibraryService
from library_management.observer import InMemoryNotifier, LibraryEvent


class CatalogEventsTests(unittest.TestCase):
    def setUp(self):
        DatabaseConnection.reset_for_tests()
        self.addCleanup(DatabaseConnection.reset_for_tests)
        self.library = LibraryService()

    def test_event_titles_follow_edits(self):
        log = InMemoryNotifier()
        self.library.subscribe(log)
        book = self.library.add_book(title="Draft", author="A")
        self.library.update_book(book.id, title="Final")
        self.library.delete_book(book.id)
        self.assertEqual(log.events, [
            LibraryEvent("created", book.id, "Draft"),
            LibraryEvent("updated", book.id, "Final"),
            LibraryEvent("deleted", book.id, "Final"),
        ])

    def test_missing_records_emit_no_events(self):
        log = InMemoryNotifier()
        self.library.subscribe(log)
        self.assertIsNone(self.library.update_book(42, title="Missing"))
        self.assertIsNone(self.library.delete_book(42))
        self.assertEqual(log.events, [])
