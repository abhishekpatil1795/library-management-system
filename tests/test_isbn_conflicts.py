import unittest

from library_management import DatabaseConnection, LibraryService


class IsbnConflictsTests(unittest.TestCase):
    def setUp(self):
        DatabaseConnection.reset_for_tests()
        self.addCleanup(DatabaseConnection.reset_for_tests)
        self.library = LibraryService()

    def test_duplicate_update_does_not_change_either_record(self):
        first = self.library.add_book(title="First", author="A", isbn="001")
        second = self.library.add_book(title="Second", author="B", isbn="002")
        with self.assertRaises(ValueError):
            self.library.update_book(second.id, title="Changed", isbn=first.isbn)
        self.assertEqual(self.library.list_books(), [first, second])

    def test_multiple_unknown_isbns_are_allowed(self):
        self.library.add_book(title="First", author="A")
        self.library.add_book(title="Second", author="B", isbn="  ")
        self.assertEqual([book.isbn for book in self.library.list_books()], [None, None])
