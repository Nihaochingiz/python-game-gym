import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, dash_streak('DDXDDDXD'), 3)

    def test_02(self):
        exact(self, dash_streak('DDD'), 3)

    def test_03(self):
        exact(self, dash_streak(''), 0)
