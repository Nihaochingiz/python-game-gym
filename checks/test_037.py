import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, cell_index('2, 1', 4), 9)

    def test_02(self):
        with self.assertRaises(ValueError):
            cell_index('0,4', 4)

    def test_03(self):
        with self.assertRaises(ValueError):
            cell_index('0,0', 0)

    def test_04(self):
        with self.assertRaises(ValueError):
            cell_index('2', 4)
