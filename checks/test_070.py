import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, list(cargo_units([('metal', 2), ('water', 0), ('food', 1)])), ['metal', 'metal', 'food'])

    def test_02(self):
        exact(self, list(cargo_units(iter([]))), [])

    def test_03(self):
        exact(self, next(cargo_units([('bulk', 10**12)])), 'bulk')
