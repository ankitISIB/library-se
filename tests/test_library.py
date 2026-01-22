import unittest
from src.library import Library

class TestSprint1(unittest.TestCase):

    def test_add_book_success(self):
        lib = Library()
        lib.add_book("B1", "1984", "Orwell")
        self.assertIn("B1", lib.books)

    def test_add_duplicate_book(self):
        lib = Library()
        lib.add_book("B1", "1984", "Orwell")
        with self.assertRaises(ValueError):
            lib.add_book("B1", "Animal Farm", "Orwell")

if __name__ == "__main__":
    unittest.main()
class TestSprint2(unittest.TestCase):

    def test_borrow_book(self):
        lib = Library()
        lib.add_book("B2", "Dune", "Herbert")
        lib.borrow_book("B2")
        self.assertEqual(lib.books["B2"]["status"], "Borrowed")

    def test_borrow_unavailable_book(self):
        lib = Library()
        lib.add_book("B2", "Dune", "Herbert")
        lib.borrow_book("B2")
        with self.assertRaises(ValueError):
            lib.borrow_book("B2")

    def test_return_book(self):
        lib = Library()
        lib.add_book("B2", "Dune", "Herbert")
        lib.borrow_book("B2")
        lib.return_book("B2")
        self.assertEqual(lib.books["B2"]["status"], "Available")

class TestSprint3(unittest.TestCase):

    def test_report_header(self):
        lib = Library()
        report = lib.generate_report()
        self.assertIn("ID\tTITLE\tAUTHOR\tSTATUS", report)

    def test_report_contains_book(self):
        lib = Library()
        lib.add_book("B3", "It", "King")
        report = lib.generate_report()
        self.assertIn("B3\tIt\tKing\tAvailable", report)

