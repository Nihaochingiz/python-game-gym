import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, reward_multiplier(3)(lambda a, b=1: a + b)(2, b=5), 21)

    def test_02(self):
        exact(self, reward_multiplier(0)(lambda: 5)(), 0)

    def test_03(self):
        exact(self, reward_multiplier(2)(abs).__name__, 'abs')
