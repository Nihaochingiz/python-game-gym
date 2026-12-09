import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, party_gold(type('Hero', (), {'gold': lambda self: 70})(), type('Courier', (), {'gold': lambda self: 10})()), 80)

    def test_02(self):
        exact(self, party_gold(type('Empty', (), {'gold': lambda self: 0})(), type('Empty', (), {'gold': lambda self: 0})()), 0)

    def test_03(self):
        exact(self, __import__('typing').Protocol in GoldSource.__bases__, True)

    def test_04(self):
        exact(self, __import__('typing').get_type_hints(GoldSource.gold), {'return': int})

    def test_05(self):
        exact(self, __import__('typing').get_type_hints(party_gold), {'left': GoldSource, 'right': GoldSource, 'return': int})
