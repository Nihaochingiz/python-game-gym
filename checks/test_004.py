import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, escapes(4, 4, True), True)

    def test_02(self):
        exact(self, escapes(9, 2, False), False)

    def test_03(self):
        exact(self, escapes(4, 5, True), False)
