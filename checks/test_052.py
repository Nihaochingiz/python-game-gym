import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, Backpack(0).add('stone'), False)

    def test_02(self):
        exact(self, (lambda bag: (bag.add('wood'), bag.add('wood'), bag.add('sand'), bag.items()))(Backpack(2)), (True, True, False, ['wood', 'wood']))

    def test_03(self):
        exact(self, (lambda bag: (bag.items().append('wood'), bag.items(), Backpack(4).items()))(Backpack(4)), (None, [], []))
