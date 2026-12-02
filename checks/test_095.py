import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, str(season_cost(['0.105', '0.105'])), '0.21')

    def test_02(self):
        exact(self, str(season_cost(iter(['-0.005']))), '-0.01')

    def test_03(self):
        exact(self, (type(season_cost([])).__name__, str(season_cost([]))), ('Decimal', '0.00'))
