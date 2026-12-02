import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, Cleric('Mira').role(), 'healer')

    def test_02(self):
        exact(self, (Cleric('Mira').name, isinstance(Cleric('Mira'), Adventurer)), ('Mira', True))

    def test_03(self):
        exact(self, Adventurer('Mira').role(), 'adventurer')
