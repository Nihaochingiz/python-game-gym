import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, database("CREATE TABLE raids(raid TEXT, cleared INTEGER); INSERT INTO raids VALUES ('Z',1),('Z',1),('A',1),('A',0);", lambda db: active_raids(db, 2)), [('Z', 2)])

    def test_02(self):
        exact(self, database("CREATE TABLE raids(raid TEXT, cleared INTEGER); INSERT INTO raids VALUES ('A',0);", lambda db: active_raids(db, 0)), [('A', 0)])

    def test_03(self):
        exact(self, database("CREATE TABLE raids(raid TEXT, cleared INTEGER);", lambda db: active_raids(db, 1)), [])
