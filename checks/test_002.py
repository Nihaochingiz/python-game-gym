import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, buy_plan(3700, 2700, 1000), 'full')

    def test_02(self):
        exact(self, buy_plan(3699, 2700, 1000), 'rifle')

    def test_03(self):
        exact(self, buy_plan(2699, 2700, 1000), 'eco')
