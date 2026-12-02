import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, spend(10, 10), 0)

    def test_02(self):
        with self.assertRaises(ValueError):
            spend(10, 11)

    def test_03(self):
        with self.assertRaises(ValueError):
            spend(10, -1)

    def test_04(self):
        with self.assertRaises(ValueError):
            spend(-1, 0)
