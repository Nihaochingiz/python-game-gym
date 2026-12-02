import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, door_state({'simple'}, 'simple'), 'open')

    def test_02(self):
        exact(self, door_state({'simple'}, 'Simple'), 'locked')

    def test_03(self):
        with self.assertRaises(ValueError):
            door_state({''}, '')
