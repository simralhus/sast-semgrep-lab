import re
import sqlite3
import unittest

from app.books import find_books
from app.reservations import reserve_book


class BookSearchTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.execute("CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT)")
        self.db.executemany(
            "INSERT INTO books VALUES (?, ?)",
            [(1, "Dədə Qorqud"), (2, "Yeddi gözəl"), (3, "Dədə Qorqud")],
        )

    def test_title_search_returns_all_matching_ids_in_order(self):
        self.assertEqual(find_books(self.db, {"title": " Dədə Qorqud "}), [(1,), (3,)])

    def test_missing_or_blank_title_returns_empty_list(self):
        for params in ({}, {"title": "   "}):
            with self.subTest(params=params):
                self.assertEqual(find_books(self.db, params), [])

    def test_unknown_title_returns_empty_list(self):
        self.assertEqual(find_books(self.db, {"title": "Başqa kitab"}), [])


class ReservationTests(unittest.TestCase):
    def test_reservation_returns_token_and_records_book_id(self):
        with self.assertLogs("app.reservations", level="INFO") as logs:
            token = reserve_book(12)
        self.assertIsNotNone(re.fullmatch(r"[0-9a-f]{32}", token))
        self.assertTrue(any("book_id=12" in line for line in logs.output))
