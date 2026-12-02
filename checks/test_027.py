import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, craftable({'kit': {'cloth': 2}, 'bag': {'cloth': 2}, 'lamp': {'wire': 1}}, {'cloth': 2}), ['bag', 'kit'])

    def test_02(self):
        exact(self, craftable({'gift': {}}, {}), ['gift'])

    def test_03(self):
        exact(self, craftable({'kit': {'cloth': 2}}, {'cloth': 1}), [])
