import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, list(RoundNumbers(3)), [1, 2, 3])

    def test_02(self):
        with self.assertRaises(StopIteration):
            next(RoundNumbers(0))

    def test_03(self):
        exact(self, (lambda rounds: (iter(rounds) is rounds, next(rounds), list(rounds), list(rounds)))(RoundNumbers(2)), (True, 1, [2], []))
