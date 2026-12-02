import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, unique_ingredients(['salt', 'moss', 'salt', 'ice']), ['salt', 'moss', 'ice'])

    def test_02(self):
        exact(self, unique_ingredients(['A', 'a', 'A']), ['A', 'a'])

    def test_03(self):
        exact(self, unique_ingredients([]), [])
