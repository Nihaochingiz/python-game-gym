import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, stacks(130), (2, 2))

    def test_02(self):
        exact(self, stacks(64), (1, 0))

    def test_03(self):
        exact(self, stacks(0), (0, 0))
