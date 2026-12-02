import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, (len(Party(['A', 'B'])), list(Party(['A', 'B']))), (2, ['A', 'B']))

    def test_02(self):
        exact(self, (lambda p: (list(p), list(p)))(Party(iter(['A', 'A']))), (['A', 'A'], ['A', 'A']))

    def test_03(self):
        exact(self, (lambda names: (lambda p: (names.append('B'), list(p))[-1])(Party(names)))(['A']), ['A'])
