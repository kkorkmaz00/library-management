import unittest
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import database
from database import initialize_db, get_connection
import library

TEST_DB = "test_library.db"

def setup_test_db():
    database.DB_NAME = TEST_DB
    initialize_db()

def teardown_test_db():
    import gc
    gc.collect()
    if os.path.exists(TEST_DB):
        try:
            os.remove(TEST_DB)
        except PermissionError:
            pass

class TestBooks(unittest.TestCase):

    def setUp(self):
        setup_test_db()

    def tearDown(self):
        teardown_test_db()

    def test_add_book(self):
        library.add_book("1984", "George Orwell", 1949)
        books = library.list_books()
        self.assertEqual(len(books), 1)
        self.assertEqual(books[0][1], "1984")

    def test_list_books_empty(self):
        books = library.list_books()
        self.assertEqual(books, [])

    def test_delete_book(self):
        library.add_book("1984", "George Orwell", 1949)
        books = library.list_books()
        library.delete_book(books[0][0])
        self.assertEqual(library.list_books(), [])

    def test_update_book(self):
        library.add_book("1984", "George Orwell", 1949)
        books = library.list_books()
        library.update_book(books[0][0], "Animal Farm", "George Orwell", 1945)
        updated = library.list_books()
        self.assertEqual(updated[0][1], "Animal Farm")

    def test_book_available_by_default(self):
        library.add_book("1984", "George Orwell", 1949)
        books = library.list_books()
        self.assertEqual(books[0][4], 1)


class TestMembers(unittest.TestCase):

    def setUp(self):
        teardown_test_db()
        setup_test_db()

    def tearDown(self):
        teardown_test_db()

    def test_add_member(self):
        library.add_member("Alice", "alice@example.com")
        members = library.list_members()
        self.assertEqual(len(members), 1)
        self.assertEqual(members[0][1], "Alice")

    def test_list_members_empty(self):
        members = library.list_members()
        self.assertEqual(members, [])

    def test_delete_member(self):
        library.add_member("Alice", "alice@example.com")
        members = library.list_members()
        library.delete_member(members[0][0])
        self.assertEqual(library.list_members(), [])

    def test_duplicate_email(self):
        library.add_member("Alice", "alice@example.com")
        with self.assertRaises(Exception):
            library.add_member("Bob", "alice@example.com")


class TestBorrowings(unittest.TestCase):

    def setUp(self):
        teardown_test_db()
        setup_test_db()
        library.add_book("1984", "George Orwell", 1949)
        library.add_member("Alice", "alice@example.com")

    def tearDown(self):
        teardown_test_db()

    def test_borrow_book(self):
        books = library.list_books()
        members = library.list_members()
        result = library.borrow_book(books[0][0], members[0][0])
        self.assertTrue(result)

    def test_borrow_makes_book_unavailable(self):
        books = library.list_books()
        members = library.list_members()
        library.borrow_book(books[0][0], members[0][0])
        updated = library.list_books()
        self.assertEqual(updated[0][4], 0)

    def test_borrow_unavailable_book(self):
        books = library.list_books()
        members = library.list_members()
        library.borrow_book(books[0][0], members[0][0])
        result = library.borrow_book(books[0][0], members[0][0])
        self.assertFalse(result)

    def test_return_book(self):
        books = library.list_books()
        members = library.list_members()
        library.borrow_book(books[0][0], members[0][0])
        library.return_book(books[0][0])
        updated = library.list_books()
        self.assertEqual(updated[0][4], 1)

    def test_list_borrowings(self):
        books = library.list_books()
        members = library.list_members()
        library.borrow_book(books[0][0], members[0][0])
        borrowings = library.list_borrowings()
        self.assertEqual(len(borrowings), 1)

    def test_return_sets_return_date(self):
        books = library.list_books()
        members = library.list_members()
        library.borrow_book(books[0][0], members[0][0])
        library.return_book(books[0][0])
        borrowings = library.list_borrowings()
        self.assertIsNotNone(borrowings[0][4])


if __name__ == "__main__":
    unittest.main()