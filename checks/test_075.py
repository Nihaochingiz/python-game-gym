import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, merge_windows([(4, 8), (1, 4), (12, 14), (3, 5)]), [(1, 8), (12, 14)])

    def test_02(self):
        exact(self, merge_windows([]), [])

    def test_03(self):
        exact(self, merge_windows([(1, 9), (2, 3)]), [(1, 9)])
