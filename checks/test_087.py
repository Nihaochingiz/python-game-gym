import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, database("CREATE TABLE laps(track TEXT, time_ms INTEGER); INSERT INTO laps VALUES ('A',12),('B',4),('A',8);", lambda db: best_time(db, 'A')), 8)

    def test_02(self):
        exact(self, database("CREATE TABLE laps(track TEXT, time_ms INTEGER); INSERT INTO laps VALUES ('A',8);", lambda db: best_time(db, 'a')), None)

    def test_03(self):
        exact(self, database("CREATE TABLE laps(track TEXT, time_ms INTEGER);", lambda db: best_time(db, 'A')), None)
