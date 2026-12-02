import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, export_cargo({'ore': 2, 'аргон': 3}), '{"ore":2,"аргон":3}')

    def test_02(self):
        exact(self, export_cargo({'z': 1, 'a': 4}), '{"a":4,"z":1}')

    def test_03(self):
        exact(self, export_cargo({}), '{}')
