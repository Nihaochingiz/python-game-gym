import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, fixture('24000\n\n 23500\n', best_from_file), 23500)

    def test_02(self):
        exact(self, fixture(' \n', best_from_file), None)

    def test_03(self):
        with self.assertRaises(ValueError):
            fixture('24000\ninvalid\n', best_from_file)
