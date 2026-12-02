import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, str(PokemonCard('Abra', 5)), 'Abra Lv.5')

    def test_02(self):
        exact(self, len({PokemonCard('Abra', 5), PokemonCard('Abra', 5), PokemonCard('Abra', 6)}), 2)

    def test_03(self):
        with self.assertRaises(AttributeError):
            setattr(PokemonCard('Abra', 1), 'level', 2)
