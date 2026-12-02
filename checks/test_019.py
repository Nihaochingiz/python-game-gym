import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, island_sign('  Луна ', 6), 'Луна..')

    def test_02(self):
        exact(self, island_sign('Island', 3), 'Isl')

    def test_03(self):
        exact(self, island_sign('X', 0), '')
