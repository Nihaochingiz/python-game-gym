import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, species_counts(['Eevee', 'Abra', 'Eevee']), {'Eevee': 2, 'Abra': 1})

    def test_02(self):
        exact(self, species_counts([]), {})

    def test_03(self):
        exact(self, species_counts(['Abra', 'abra']), {'Abra': 1, 'abra': 1})
