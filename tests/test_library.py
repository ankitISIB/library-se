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

