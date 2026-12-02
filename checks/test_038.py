import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, extra_lives(99), 0)

    def test_02(self):
        exact(self, extra_lives(100), 1)

    def test_03(self):
        exact(self, extra_lives(15, 7), 2)

    def test_04(self):
        with self.assertRaises(ValueError):
            extra_lives(5, 0)
