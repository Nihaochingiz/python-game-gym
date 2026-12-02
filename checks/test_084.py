import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, database("CREATE TABLE sales(id INTEGER PRIMARY KEY, item TEXT, count INTEGER);", lambda db: (record_sale(db, 'a', 2), record_sale(db, "b's", 1), db.execute('SELECT item,count FROM sales ORDER BY id').fetchall())), (1, 2, [('a', 2), ("b's", 1)]))

    def test_02(self):
        with self.assertRaises(ValueError):
            database("CREATE TABLE sales(id INTEGER PRIMARY KEY, item TEXT, count INTEGER);", lambda db: record_sale(db, 'a', 0))

    def test_03(self):
        exact(self, database("CREATE TABLE sales(id INTEGER PRIMARY KEY, item TEXT, count INTEGER);", lambda db: (record_sale(db, 'a', 1), db.rollback(), db.execute('SELECT COUNT(*) FROM sales').fetchone()[0])), (1, None, 0))
