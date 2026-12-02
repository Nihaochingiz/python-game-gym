import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, database("CREATE TABLE goals(player TEXT, minute INTEGER); INSERT INTO goals VALUES ('Ada',1),('Ada',2),('Lin',3);", lambda db: goals_for(db, 'Ada')), 2)

    def test_02(self):
        exact(self, database("CREATE TABLE goals(player TEXT, minute INTEGER);", lambda db: goals_for(db, 'Lin')), 0)

    def test_03(self):
        exact(self, database("CREATE TABLE goals(player TEXT, minute INTEGER); INSERT INTO goals VALUES ('Ada',1);", lambda db: goals_for(db, "' OR 1=1 --")), 0)
