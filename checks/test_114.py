import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, (lambda turn: (turn(-3), turn(-2)))(limited_plays(2)(abs)), (3, 2))

    def test_02(self):
        with self.assertRaises(RuntimeError):
            limited_plays(0)(abs)(-1)

    def test_03(self):
        with self.assertRaises(RuntimeError):
            (lambda turn: (turn(-3), turn(-2)))(limited_plays(1)(abs))

    def test_04(self):
        exact(self, (lambda decorate: (decorate(abs)(-3), decorate(abs)(-4), decorate(abs).__name__))(limited_plays(1)), (3, 4, 'abs'))
