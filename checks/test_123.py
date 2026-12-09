import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, winning_side(2, 1), 'CT')

    def test_02(self):
        exact(self, winning_side(0, 0), 'draw')

    def test_03(self):
        exact(self, winning_side(1, 2), 'T')

    def test_04(self):
        exact(self, __import__('typing').get_type_hints(winning_side), {'ct': int, 't': int, 'return': __import__('typing').Literal['CT', 'T', 'draw']})
