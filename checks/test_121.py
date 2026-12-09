import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, round_balance(1200, 300), 1500)

    def test_02(self):
        exact(self, round_balance(0, 0), 0)

    def test_03(self):
        exact(self, __import__('typing').get_type_hints(round_balance), {'balance': int, 'reward': int, 'return': int})
