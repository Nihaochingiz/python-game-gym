import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, wagons(201, 100), 3)

    def test_02(self):
        exact(self, wagons(200, 100), 2)

    def test_03(self):
        exact(self, wagons(0, 100), 0)
