import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, list(rolling_harvest(iter([6, 3, 5, 2]), 2)), [6, 5, 5])

    def test_02(self):
        exact(self, list(rolling_harvest([2], 3)), [])

    def test_03(self):
        with self.assertRaises(ValueError):
            list(rolling_harvest([], 0))

    def test_04(self):
        exact(self, (lambda days: (next(rolling_harvest(days, 2)), next(days)))(iter([7, 6, 5])), (7, 5))
