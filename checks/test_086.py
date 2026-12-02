import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, database("CREATE TABLE wallets(name TEXT PRIMARY KEY, balance INTEGER); INSERT INTO wallets VALUES ('A',10),('B',0);", lambda db: (transfer(db, 'A', 'B', 10), db.execute('SELECT balance FROM wallets ORDER BY name').fetchall())), (None, [(0,), (10,)]))

    def test_02(self):
        with self.assertRaises(ValueError):
            database("CREATE TABLE wallets(name TEXT PRIMARY KEY, balance INTEGER); INSERT INTO wallets VALUES ('A',10);", lambda db: transfer(db, 'A', 'A', 1))

    def test_03(self):
        exact(self, database("CREATE TABLE wallets(name TEXT PRIMARY KEY, balance INTEGER); INSERT INTO wallets VALUES ('A',10);", lambda db: after_error(lambda: transfer(db, 'A', 'B', 2), lambda: db.execute('SELECT balance FROM wallets').fetchone()[0])), 10)
