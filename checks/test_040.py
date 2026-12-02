import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, check_overtime(lambda a, b: a == b), True)

    def test_02(self):
        exact(self, check_overtime(lambda a, b: 1 if a == b else 0), False)

    def test_03(self):
        exact(self, check_overtime(lambda a, b: a >= b), False)

    def test_04(self):
        exact(self, check_overtime(lambda a, b: { (0, 0): False }[(a, b)]), False)
