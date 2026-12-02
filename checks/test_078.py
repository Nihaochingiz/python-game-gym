import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, best_window([2, 7, -1, 5], 2), 9)

    def test_02(self):
        exact(self, best_window([-3, -7, -1], 1), -1)

    def test_03(self):
        exact(self, best_window([1, 2, 3], 3), 6)
