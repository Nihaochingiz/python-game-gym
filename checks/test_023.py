import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, merge_loot([{'ore': 2}, {'ore': 4, 'gem': 1}]), {'ore': 6, 'gem': 1})

    def test_02(self):
        exact(self, merge_loot([]), {})

    def test_03(self):
        exact(self, merge_loot([{}, {'coin': 5}, {'coin': 1}]), {'coin': 6})
