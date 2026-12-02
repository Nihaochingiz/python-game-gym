import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, budget_csv([('North, East', 4)]), 'district,cost\n"North, East",4\n')

    def test_02(self):
        exact(self, budget_csv([]), 'district,cost\n')

    def test_03(self):
        exact(self, budget_csv([('A "B"', 1), ('C', 0)]), 'district,cost\n"A ""B""",1\nC,0\n')
