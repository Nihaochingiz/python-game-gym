import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, database("CREATE TABLE highs(player TEXT PRIMARY KEY, score INTEGER);", lambda db: (save_high(db, 'A', 7), save_high(db, 'A', 4), save_high(db, 'A', 12))), (7, 7, 12))

    def test_02(self):
        exact(self, database("CREATE TABLE highs(player TEXT PRIMARY KEY, score INTEGER); INSERT INTO highs VALUES ('B',10);", lambda db: save_high(db, 'B', 10)), 10)

    def test_03(self):
        exact(self, database("CREATE TABLE highs(player TEXT PRIMARY KEY, score INTEGER);", lambda db: (save_high(db, 'A', 7), save_high(db, 'B', 4), db.execute('SELECT * FROM highs ORDER BY player').fetchall())), (7, 4, [('A', 7), ('B', 4)]))
