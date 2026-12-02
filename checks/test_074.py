import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, district_total((2, [(3, []), (1, [(4, [])])])), 10)

    def test_02(self):
        exact(self, district_total((0, [])), 0)

    def test_03(self):
        exact(self, district_total((5, [(5, [])])), 10)
