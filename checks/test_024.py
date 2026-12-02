import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, rank_players({'Cy': 10, 'A': 10, 'B': 11}), ['B', 'A', 'Cy'])

    def test_02(self):
        exact(self, rank_players({'A': 0, 'B': 2}), ['B', 'A'])

    def test_03(self):
        exact(self, rank_players({}), [])
