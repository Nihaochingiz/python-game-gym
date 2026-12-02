import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, deepest([4, -2, 6, -7]), 8)

    def test_02(self):
        exact(self, deepest([-4, 1]), 0)

    def test_03(self):
        exact(self, deepest([]), 0)
