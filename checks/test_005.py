import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, heal(42, 80, 20), 62)

    def test_02(self):
        exact(self, heal(77, 80, 20), 80)

    def test_03(self):
        exact(self, heal(0, 80, 20), 0)
