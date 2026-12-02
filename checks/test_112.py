import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, requires_level(3)(lambda level, coins=0: level + coins)(level=3, coins=7), 10)

    def test_02(self):
        with self.assertRaises(PermissionError):
            requires_level(9)(lambda level: 1 / 0)(8)

    def test_03(self):
        exact(self, requires_level(1)(abs).__name__, 'abs')
