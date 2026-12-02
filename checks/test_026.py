import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, group_cities([('A', 'X'), ('B', 'Z'), ('A', 'Y')]), {'A': ['X', 'Y'], 'B': ['Z']})

    def test_02(self):
        exact(self, group_cities([('A', 'X'), ('A', 'X')]), {'A': ['X', 'X']})

    def test_03(self):
        exact(self, group_cities([]), {})
