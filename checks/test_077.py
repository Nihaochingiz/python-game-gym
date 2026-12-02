import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, district_count({'a': ['b'], 'b': ['a'], 'c': []}), 2)

    def test_02(self):
        exact(self, district_count({}), 0)

    def test_03(self):
        exact(self, district_count({'a': ['b', 'c'], 'b': ['a'], 'c': ['a']}), 1)
