import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, (lambda log: (timed_lap(iter([10, 16]).__next__, log)(abs)(-9), log))([]), (9, [6]))

    def test_02(self):
        exact(self, (lambda log: after_error(lambda: timed_lap(iter([3, 12]).__next__, log)(int)('bad'), lambda: log))([]), [9])

    def test_03(self):
        exact(self, (lambda log: (timed_lap(iter([]).__next__, log)(abs).__name__, log))([]), ('abs', []))
