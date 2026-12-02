import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, database("CREATE TABLE visits(day TEXT, visitor TEXT); INSERT INTO visits VALUES ('2026-04-02','A'),('2026-04-01','A'),('2026-04-01','A'),('2026-04-01','B');", day_visitors), [('2026-04-01', 2), ('2026-04-02', 1)])

    def test_02(self):
        exact(self, database("CREATE TABLE visits(day TEXT, visitor TEXT);", day_visitors), [])

    def test_03(self):
        exact(self, database("CREATE TABLE visits(day TEXT, visitor TEXT); INSERT INTO visits VALUES ('2026-04-01','A'),('2026-04-01','a');", day_visitors), [('2026-04-01', 2)])
