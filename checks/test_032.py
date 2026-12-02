import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, kda(6, 4, 3), 2.25)

    def test_02(self):
        exact(self, kda(1, 0, 3), 4.0)

    def test_03(self):
        with self.assertRaises(ValueError):
            kda(1, -1, 3)
