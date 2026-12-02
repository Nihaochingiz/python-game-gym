import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, list(merge_events([(1, 'a'), (3, 'z')], [(2, 'b'), (3, 'y')])), [(1, 'a'), (2, 'b'), (3, 'z'), (3, 'y')])

    def test_02(self):
        exact(self, list(merge_events([], iter([(3, 'event')]))), [(3, 'event')])

    def test_03(self):
        exact(self, next(merge_events(((i, 'left') for i in range(10**12)), [(8, 'right')])), (0, 'left'))
