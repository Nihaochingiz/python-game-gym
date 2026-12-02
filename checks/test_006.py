import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, harvest_day(23, 5), 28)

    def test_02(self):
        exact(self, harvest_day(24, 5), None)

    def test_03(self):
        exact(self, harvest_day(1, 4), 5)
