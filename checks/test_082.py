import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, database("CREATE TABLE rounds(player TEXT, kills INTEGER); INSERT INTO rounds VALUES ('B',2),('B',3),('A',5),('C',6);", lambda db: leaderboard(db, 2)), [('C', 6), ('A', 5)])

    def test_02(self):
        exact(self, database("CREATE TABLE rounds(player TEXT, kills INTEGER);", lambda db: leaderboard(db, 5)), [])

    def test_03(self):
        exact(self, database("CREATE TABLE rounds(player TEXT, kills INTEGER); INSERT INTO rounds VALUES ('A',1);", lambda db: leaderboard(db, 0)), [])
