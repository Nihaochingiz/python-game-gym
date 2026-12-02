import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, block_needed([3, 5, 6], 8), 2)

    def test_02(self):
        exact(self, block_needed([3], 0), 0)

    def test_03(self):
        exact(self, block_needed([1, 2], 4), None)
