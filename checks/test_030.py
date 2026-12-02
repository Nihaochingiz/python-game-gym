import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, common_hours([[7, 8, 9], [9, 8], [8, 10]]), [8])

    def test_02(self):
        exact(self, common_hours([[3, 1, 3]]), [1, 3])

    def test_03(self):
        exact(self, common_hours([]), [])
