import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, final_laps([37, 35, 33], 2), [35, 33])

    def test_02(self):
        exact(self, final_laps([37, 35], 0), [])

    def test_03(self):
        exact(self, final_laps([37], 4), [37])
