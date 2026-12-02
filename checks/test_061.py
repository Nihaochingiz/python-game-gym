import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, [next(room_ids(3))], [3])

    def test_02(self):
        exact(self, (lambda ids: (next(ids), next(ids), next(ids)))(room_ids(-2)), (-2, -1, 0))

    def test_03(self):
        exact(self, iter((ids := room_ids(5))) is ids, True)
