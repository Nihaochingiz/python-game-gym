import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, list(batches(iter('ABCDE'), 2)), [('A', 'B'), ('C', 'D'), ('E',)])

    def test_02(self):
        exact(self, list(batches([], 2)), [])

    def test_03(self):
        with self.assertRaises(ValueError):
            list(batches([1], 0))
