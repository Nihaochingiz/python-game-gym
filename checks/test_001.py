import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, farm_gold(7, 42, 100), 394)

    def test_02(self):
        exact(self, farm_gold(0, 40, 100), 100)

    def test_03(self):
        exact(self, farm_gold(3, 37), 111)
