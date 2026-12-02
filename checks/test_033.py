import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, parse_score('13: 5'), (13, 5))

    def test_02(self):
        with self.assertRaises(ValueError):
            parse_score('7:2:1')

    def test_03(self):
        with self.assertRaises(ValueError):
            parse_score('-2:3')

    def test_04(self):
        with self.assertRaises(ValueError):
            parse_score('x:3')
