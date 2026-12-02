import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, all_listings({1: (['a'], True), 2: ([], True), 3: (['b'], False)}.__getitem__), ['a', 'b'])

    def test_02(self):
        exact(self, all_listings({1: ([], False)}.__getitem__), [])

    def test_03(self):
        exact(self, all_listings({1: ([1, 1], True), 2: ([2], False)}.__getitem__), [1, 1, 2])
