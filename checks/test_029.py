import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, upgraded({'a': 7, 'b': 2, 'c': 3}), {'a': 2, 'c': 1})

    def test_02(self):
        exact(self, upgraded({'a': 0}), {})

    def test_03(self):
        exact(self, upgraded({'a': 12}), {'a': 4})
