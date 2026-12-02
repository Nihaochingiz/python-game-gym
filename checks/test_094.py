import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, run_roster(load_roster, [9, 2, 9]), ['p9', 'p2', 'p9'])

    def test_02(self):
        exact(self, run_roster(load_roster, []), [])

    def test_03(self):
        with self.assertRaises(ValueError):
            run_roster(load_roster, [4, -1])

    def test_04(self):
        exact(self, run_roster(load_roster, [1, 2], rendezvous=True), ['p1', 'p2'])
