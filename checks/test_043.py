import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, csv_kills('player,kills\nAda,2\nAda,3\n'), {'Ada': 5})

    def test_02(self):
        exact(self, csv_kills('player,kills\n"Blue, Jr.",7\n'), {'Blue, Jr.': 7})

    def test_03(self):
        exact(self, csv_kills('player,kills\n'), {})
