import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, upgrade_cost(4, 50, 15), 110)

    def test_02(self):
        exact(self, upgrade_cost(0, 35, 10), 35)

    def test_03(self):
        exact(self, upgrade_cost(9, 42, 0), 42)
