import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, (lambda a: [a.use(t) for t in (0, 3, 5, 6, 10)])(Ability(5)), [True, False, True, False, True])

    def test_02(self):
        exact(self, (lambda a: [a.use(2), a.use(2)])(Ability(0)), [True, True])

    def test_03(self):
        exact(self, (lambda a, b: (a.use(0), b.use(0)))(Ability(5), Ability(5)), (True, True))
