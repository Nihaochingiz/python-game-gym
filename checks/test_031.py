import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, parse_x(' -30 '), -30)

    def test_02(self):
        with self.assertRaises(ValueError):
            parse_x('30001')

    def test_03(self):
        with self.assertRaises(ValueError):
            parse_x('1.5')

    def test_04(self):
        exact(self, parse_x('-30000'), -30000)
