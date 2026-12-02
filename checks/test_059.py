import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, Dive(22).depth, 0)

    def test_02(self):
        exact(self, (lambda d: (d.descend(8), d.descend(9), d.depth))(Dive(10)), (8, 10, 10))

    def test_03(self):
        with self.assertRaises(AttributeError):
            setattr(Dive(9), 'depth', 4)
