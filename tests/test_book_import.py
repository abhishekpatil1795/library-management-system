import unittest

from library_management import BookFactory


class BookImportTests(unittest.TestCase):
    def test_import_preserves_id_and_normalizes_text(self):
        row = {"id": 9, "title": " Dune ", "author": " Frank Herbert ", "isbn": " "}
        book = BookFactory.from_mapping(row)
        self.assertEqual((book.id, book.title, book.author), (9, "Dune", "Frank Herbert"))
        self.assertIsNone(book.isbn)

    def test_year_bounds(self):
        row = {"title": "Dune", "author": "Frank Herbert"}
        for year in (0, 9999):
            self.assertEqual(BookFactory.create(**row, year=year).year, year)
        for year in (-1, 10000):
            with self.assertRaises(ValueError):
                BookFactory.create(**row, year=year)
