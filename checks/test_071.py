import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, timing_index([1, 4, 4, 8], 4), 1)

    def test_02(self):
        exact(self, timing_index([1, 4], 9), 2)

    def test_03(self):
        exact(self, timing_index([], 9), 0)

    def test_04(self):
        exact(self, timing_index(range(10**12), 10**11), 100000000000)
