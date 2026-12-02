import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, jumps(10, 4), [6, 2])

    def test_02(self):
        exact(self, jumps(8, 4), [4, 0])

    def test_03(self):
        exact(self, jumps(1, 4), [])
