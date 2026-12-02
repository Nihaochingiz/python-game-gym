import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, Crop(1).ready(), False)

    def test_02(self):
        exact(self, (lambda c: (c.water(), c.ready(), c.water(), c.ready()))(Crop(2)), (1, False, 2, True))

    def test_03(self):
        exact(self, (lambda c: (c.water(), c.water(), c.ready()))(Crop(1)), (1, 2, True))
