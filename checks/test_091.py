import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, load_profile({'/players/7': (200, '{"name":"Луна"}')}.__getitem__, 7), 'Луна')

    def test_02(self):
        exact(self, load_profile(lambda path: (404, 'not json'), 7), None)

    def test_03(self):
        with self.assertRaises(RuntimeError):
            load_profile(lambda path: (503, ''), 7)
