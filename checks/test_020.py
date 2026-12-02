import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, ascent(11, 4), [7, 3, 0])

    def test_02(self):
        exact(self, ascent(4, 4), [0])

    def test_03(self):
        exact(self, ascent(0, 3), [])
