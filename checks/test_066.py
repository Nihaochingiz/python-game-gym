import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, time_deltas(iter([20, 17, 22])), [-3, 5])

    def test_02(self):
        exact(self, time_deltas([4]), [])

    def test_03(self):
        exact(self, time_deltas([]), [])
