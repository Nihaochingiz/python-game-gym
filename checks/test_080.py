import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, fewest_tokens(6, [1, 3, 4]), 2)

    def test_02(self):
        exact(self, fewest_tokens(5, [2, 4]), None)

    def test_03(self):
        exact(self, fewest_tokens(0, []), 0)
