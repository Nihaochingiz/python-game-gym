import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, rarity_index([('sword', 'rare'), ('ring', 'rare'), ('ring', 'mythic')]), {'rare': {'sword', 'ring'}, 'mythic': {'ring'}})

    def test_02(self):
        exact(self, rarity_index([('a', 'r'), ('a', 'r')]), {'r': {'a'}})

    def test_03(self):
        exact(self, rarity_index([]), {})
