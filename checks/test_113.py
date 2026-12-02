import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, (lambda drill: (drill.calls, drill(-4), drill(-3), drill.calls))(count_drills(abs)), (0, 4, 3, 2))

    def test_02(self):
        exact(self, (lambda drill: (drill(-1), count_drills(abs).calls, drill.__name__))(count_drills(abs)), (1, 0, 'abs'))

    def test_03(self):
        exact(self, (lambda drill: after_error(lambda: drill('miss'), lambda: drill.calls))(count_drills(int)), 1)
