import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, normalize_role('  MiD '), 'mid')

    def test_02(self):
        with self.assertRaises(ValueError):
            normalize_role('coach')

    def test_03(self):
        exact(self, normalize_role('ADC'), 'adc')
