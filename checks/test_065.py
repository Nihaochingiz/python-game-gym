import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, (lambda s: (lambda c: (c.__enter__() is s, s['paused'], bool(c.__exit__(None, None, None)), s['paused']))(paused(s)))({'paused': False}), (True, True, False, False))

    def test_02(self):
        exact(self, (lambda s: (lambda c: (c.__enter__() is s, bool(c.__exit__(ValueError, ValueError('x'), None)), s['paused']))(paused(s)))({'paused': False}), (True, False, False))

    def test_03(self):
        exact(self, (lambda s: (lambda c: (c.__enter__() is s, bool(c.__exit__(None, None, None)), s['paused']))(paused(s)))({'paused': True}), (True, False, True))
