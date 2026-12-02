import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, valid_pings([' 12', 'x', '-2', '0']), [12, 0])

    def test_02(self):
        exact(self, valid_pings(['3.5', 'none']), [])

    def test_03(self):
        exact(self, valid_pings(['7', '7']), [7, 7])
