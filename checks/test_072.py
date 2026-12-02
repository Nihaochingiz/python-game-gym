import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, shortest_steps({'a': ['b', 'c'], 'b': ['a'], 'c': ['d']}, 'a', 'd'), 2)

    def test_02(self):
        exact(self, shortest_steps({'a': ['b'], 'b': ['a']}, 'a', 'd'), None)

    def test_03(self):
        exact(self, shortest_steps({}, 'a', 'a'), 0)
