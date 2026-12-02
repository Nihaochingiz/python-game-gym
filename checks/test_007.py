import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, outcome(4, 2), 'win')

    def test_02(self):
        exact(self, outcome(0, 0), 'draw')

    def test_03(self):
        exact(self, outcome(2, 3), 'loss')
